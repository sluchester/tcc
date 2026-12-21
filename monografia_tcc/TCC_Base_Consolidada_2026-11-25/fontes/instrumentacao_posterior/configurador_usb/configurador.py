#!/usr/bin/env python3
"""Configurador USB do Gateway EV1527 → Matter. Execute com Python 3.10+."""
import argparse
from collections import deque
from datetime import datetime
from pathlib import Path
import queue
import time
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from protocolo import ANSI, Session
from transporte import SerialLink


class App:
    def __init__(self, root, port="/dev/ttyACM0", baud=115200):
        self.root = root
        self.session = Session()
        self.link = None
        self.connected = False
        self.events = queue.Queue()
        self.history = deque(maxlen=10000)
        self.refresh_at = None
        self.clear_check_at = None
        self.controls = []
        self.metrics = None
        root.title("Gateway Matter 433 MHz — Configurador USB")
        root.geometry("980x760")
        root.minsize(780, 650)
        root.protocol("WM_DELETE_WINDOW", self.close)
        frame = ttk.Frame(root, padding=16)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Gateway Matter 433 MHz", font=("Sans", 19, "bold")).pack(anchor="w")
        ttk.Label(frame, text="Cadastre o controle EV1527 pela USB • A liga / B desliga").pack(anchor="w", pady=(4, 14))
        row = ttk.Frame(frame)
        row.pack(fill="x")
        ttk.Label(row, text="Porta do gateway:").pack(side="left")
        self.port = tk.StringVar(value=port)
        self.ports = ttk.Combobox(row, textvariable=self.port, width=24)
        self.ports.pack(side="left", padx=6)
        self.scan_button = ttk.Button(row, text="Buscar portas", command=self.scan)
        self.scan_button.pack(side="left")
        self.baud = tk.StringVar(value=str(baud))
        ttk.Label(row, text="Baud:").pack(side="left", padx=(12, 4))
        self.baud_box = ttk.Combobox(row, textvariable=self.baud, values=(115200, 9600, 57600, 230400), width=8)
        self.baud_box.pack(side="left")
        self.connect_button = ttk.Button(row, text="Conectar", command=self.toggle_connection)
        self.connect_button.pack(side="right")
        self.connection_text = tk.StringVar(value="Desconectado")
        ttk.Label(frame, textvariable=self.connection_text).pack(anchor="w", pady=(8, 12))
        cards = ttk.Frame(frame)
        cards.pack(fill="x")
        self.codes = {}
        for column, (slot, title) in enumerate((("a", "Botão A · Ligar"), ("b", "Botão B · Desligar"))):
            card = ttk.LabelFrame(cards, text=title, padding=12)
            card.grid(row=0, column=column, sticky="nsew", padx=(0, 8) if column == 0 else (8, 0))
            cards.columnconfigure(column, weight=1)
            self.codes[slot] = tk.StringVar(value="Não consultado")
            ttk.Label(card, textvariable=self.codes[slot], font=("Sans", 15)).pack(anchor="w", pady=(0, 10))
            self.button(card, "Cadastrar " + slot.upper(), lambda s=slot: self.begin(s)).pack(anchor="w")
        row = ttk.Frame(frame)
        row.pack(fill="x", pady=12)
        for title, op in (("Consultar status", "status"), ("Testar Ligar", "on"), ("Testar Desligar", "off")):
            self.button(row, title, lambda o=op: self.begin(o)).pack(side="left", padx=(0, 8))
        self.button(row, "Apagar cadastro A/B", self.clear).pack(side="right")
        self.message = tk.StringVar(value=self.session.message)
        ttk.Label(frame, textvariable=self.message, wraplength=900, font=("Sans", 11, "bold")).pack(anchor="w", pady=(0, 8))
        self.metrics = tk.StringVar(value="Contadores: aguardando consulta.")
        ttk.Label(frame, textvariable=self.metrics).pack(anchor="w")
        self.observed = tk.StringVar(value="Último evento observado: nenhum.")
        ttk.Label(frame, textvariable=self.observed, wraplength=900).pack(anchor="w", pady=6)
        ttk.Label(frame, text="Resposta Matter informa o resultado da interação. Confirme a atuação observando o LED.",
                  wraplength=900).pack(anchor="w", pady=(0, 10))
        toolbar = ttk.Frame(frame)
        toolbar.pack(fill="x")
        ttk.Label(toolbar, text="Log da sessão (últimas 10.000 linhas)").pack(side="left")
        ttk.Button(toolbar, text="Salvar log…", command=self.save_log).pack(side="right")
        box = ttk.Frame(frame)
        box.pack(fill="both", expand=True, pady=(6, 0))
        self.log = tk.Text(box, height=12, wrap="none", state="disabled", font=("Monospace", 9))
        bar = ttk.Scrollbar(box, orient="vertical", command=self.log.yview)
        self.log.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        self.log.pack(side="left", fill="both", expand=True)
        from painel_ensaios import Panel
        self.metrics = Panel(self)
        menu = tk.Menu(root)
        menu.add_command(label="Ensaios de desempenho…", command=self.metrics.show)
        root.configure(menu=menu)
        self.scan()
        self.update_controls()
        root.after(50, self.poll)

    def button(self, parent, title, action):
        widget = ttk.Button(parent, text=title, command=action)
        self.controls.append(widget)
        return widget

    def scan(self):
        try:
            from serial.tools import list_ports
            self.ports["values"] = [item.device for item in list_ports.comports()]
        except ImportError:
            self.connection_text.set("Falta pyserial. Instale as dependências conforme o LEIA-ME.")

    def toggle_connection(self):
        if self.link:
            self.link.close()
            self.connect_button.configure(state="disabled")
            return
        try:
            baud = int(self.baud.get())
            if baud <= 0 or not self.port.get().strip():
                raise ValueError
        except ValueError:
            messagebox.showerror("Conexão", "Informe uma porta e um baud rate válido.")
            return
        self.session.disconnect()
        self.events = queue.Queue()
        self.link = SerialLink(self.events)
        self.connect_button.configure(state="disabled")
        self.connection_text.set("Abrindo porta…")
        self.link.start(self.port.get().strip(), baud)
        self.update_controls()

    def begin(self, operation):
        if not self.connected or self.session.pending:
            return
        command = self.session.begin(operation, time.monotonic())
        self.link.send(command)
        if operation == "clear":
            # clear não emite ACK próprio. Uma consulta posterior verifica zeros.
            self.clear_check_at = time.monotonic() + 0.5
        self.render()

    def clear(self):
        if messagebox.askyesno("Apagar cadastro", "Desabilitar os dois códigos A/B salvos no gateway?\n"
                               "Para voltar a usar o controle será necessário cadastrá-los novamente."):
            self.begin("clear")

    def append(self, line):
        clean = ANSI.sub("", line)
        stamp = datetime.now().astimezone().isoformat(timespec="milliseconds")
        entry = f"{stamp} {clean}"
        self.history.append(entry)
        self.log.configure(state="normal")
        self.log.insert("end", entry + "\n")
        excess = int(self.log.index("end-1c").split(".")[0]) - 10001
        if excess > 0:
            self.log.delete("1.0", f"{excess + 1}.0")
        self.log.see("end")
        self.log.configure(state="disabled")

    def poll(self):
        now = time.monotonic()
        # Lote limitado mantém a interface responsiva durante tráfego Matter.
        for _ in range(200):
            try:
                kind, value = self.events.get_nowait()
            except queue.Empty:
                break
            if kind == "connected":
                self.connected = True
                self.connection_text.set("USB aberta: " + value + " — aguardando resposta do gateway")
                self.connect_button.configure(text="Desconectar", state="normal")
                self.session.message = "Aguardando estabilização da conexão…"
                self.refresh_at = now + 2
            elif kind == "line":
                self.append(value)
                if self.metrics:
                    self.metrics.receive(value)
                event, commands = self.session.receive(value, now)
                for command in commands:
                    self.link.send(command)
                if event:
                    name, data = event
                    if name == "status":
                        self.connection_text.set("Gateway RF respondeu em " + self.port.get())
                    elif name == "press":
                        self.observed.set("RF reconhecido: código " + str(data["code"]))
                    elif name == "matter_success":
                        self.observed.set("Resposta Matter de sucesso observada (sem associação exclusiva a um clique).")
            elif kind == "sent":
                self.append("[COMPUTADOR → ESP32] " + value)
            elif kind == "error":
                self.append("[ERRO SERIAL] " + value)
                messagebox.showerror("Conexão serial", value + "\n\nFeche idf.py monitor e outros programas que usam a porta.")
            elif kind == "closed":
                self.connected = False
                self.link = None
                self.refresh_at = self.clear_check_at = None
                self.session.disconnect()
                self.connection_text.set("Desconectado")
                self.connect_button.configure(text="Conectar", state="normal")
                self.observed.set("Último evento observado: aguardando nova conexão.")
        if self.connected and self.refresh_at and now >= self.refresh_at:
            self.refresh_at = None
            self.begin("status")
        if self.connected and self.clear_check_at and now >= self.clear_check_at:
            self.clear_check_at = None
            if self.session.pending == "clear":
                self.link.send("matter esp rf status")
        self.session.tick(now)
        self.render()
        self.root.after(50, self.poll)

    def render(self):
        self.message.set(self.session.message)
        status = self.session.status
        for slot in ("a", "b"):
            self.codes[slot].set("Não consultado" if status is None else
                                 (str(status[slot]) if status[slot] else "Desabilitado"))
        self.metrics.set("Contadores: aguardando consulta." if status is None else
                         f"Quadros: {status['frames']}  •  Ações RF: {status['dispatches']}  •  Perdas na fila: {status['lost_edges']}")
        self.update_controls()

    def update_controls(self):
        ready = self.connected and not self.session.pending and self.refresh_at is None and not (self.metrics and self.metrics.busy)
        for button in self.controls:
            button.configure(state="normal" if ready else "disabled")
        for widget in (self.ports, self.scan_button, self.baud_box):
            widget.configure(state="disabled" if self.link else "normal")

    def save_log(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt", initialfile="gateway-sessao.txt",
                                          filetypes=[("Texto", "*.txt")])
        if path:
            try:
                Path(path).write_text("# Configurador USB — horários do computador, não latência ponta a ponta.\n"
                                      + "\n".join(self.history) + "\n", encoding="utf-8")
            except OSError as exc:
                messagebox.showerror("Salvar log", str(exc))

    def close(self):
        if self.link:
            self.link.close()
        self.root.destroy()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", default="/dev/ttyACM0")
    parser.add_argument("--baud", type=int, default=115200)
    args = parser.parse_args()
    root = tk.Tk()
    App(root, args.port, args.baud)
    root.mainloop()


if __name__ == "__main__":
    main()
