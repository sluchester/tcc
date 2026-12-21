"""Protocolo de console do rf_adapter; sem dependência de GUI ou serial."""
import re

ANSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")
STATUS = re.compile(r"STATUS,a=(\d+),b=(\d+),frames=(\d+),dispatches=(\d+),lost_edges=(\d+)")
SAVED = re.compile(r"LEARN_SAVED,([ab]),(\d+)")
LEARN = re.compile(r"LEARN,([ab]),timeout=30s")
PRESS = re.compile(r"PRESS,t_us=(\d+),code=(\d+)")
DISPATCH = re.compile(r"DISPATCH,t_us=(\d+),action=(on|off),queue_result=([A-Z_0-9]+)")


def parse_line(line):
    """Retorna eventos somente de linhas reconhecíveis; não reconstrói log corrompido."""
    line = ANSI.sub("", line)
    if "rf_adapter:" in line:
        body = line.split("rf_adapter:", 1)[1].strip()
        match = STATUS.fullmatch(body)
        if match:
            return "status", dict(zip(("a", "b", "frames", "dispatches", "lost_edges"), map(int, match.groups())))
        match = SAVED.fullmatch(body)
        if match:
            return "saved", {"slot": match[1], "code": int(match[2])}
        match = LEARN.fullmatch(body)
        if match:
            return "learn", {"slot": match[1]}
        if body == "LEARN_TIMEOUT":
            return "learn_timeout", {}
        if "cadastro recusado" in body:
            return "rejected", {}
        match = PRESS.fullmatch(body)
        if match:
            return "press", {"code": int(match[2])}
        match = DISPATCH.fullmatch(body)
        if match:
            return "dispatch", {"action": match[2], "result": match[3]}
    # Observação global: o console antigo não fornece ID para correlacionar uma
    # resposta Matter com um clique da interface ou uma pressão RF específica.
    if "app_driver: Send command success" in line:
        return "matter_success", {}
    return None


class Session:
    """Uma operação de configuração por vez; Done nunca comprova gravação."""
    def __init__(self):
        self.pending = None
        self.deadline = 0
        self.expected = None
        self.status = None
        self.message = "Conecte ao gateway."

    def begin(self, operation, now):
        if self.pending:
            raise ValueError("Aguarde a operação atual.")
        if operation not in ("status", "a", "b", "clear", "on", "off"):
            raise ValueError("Operação inválida.")
        self.expected = None
        self.pending = operation
        self.deadline = now + (35 if operation in ("a", "b") else 8)
        if operation in ("a", "b"):
            self.message = "Solicitando cadastro de " + operation.upper() + "…"
            return "matter esp rf learn " + operation
        if operation == "clear":
            self.message = "Solicitando exclusão; aguardando leitura dos códigos…"
            return "matter esp rf clear"
        if operation in ("on", "off"):
            self.message = "Solicitando teste " + operation.upper() + "…"
            return "matter esp rf action " + operation
        self.message = "Consultando gateway…"
        return "matter esp rf status"

    def receive(self, line, now):
        event = parse_line(line)
        commands = []
        if not event:
            return event, commands
        kind, data = event
        if kind == "status":
            self.status = data
            if self.pending == "status":
                self.pending = None
                self.message = "Cadastro lido do gateway."
            elif self.pending == "clear":
                self.pending = None
                self.message = ("Cadastro excluído: A e B desabilitados." if data["a"] == data["b"] == 0
                                else "Exclusão NÃO confirmada. Consulte novamente o gateway.")
            elif self.pending == "verify":
                slot, code = self.expected
                self.pending = None
                self.message = (f"Botão {slot.upper()} salvo: {code}." if data[slot] == code
                                else "Cadastro NÃO confirmado pela leitura. Consulte novamente.")
        elif kind == "learn" and self.pending == data["slot"]:
            self.message = f"Pressione {data['slot'].upper()} no controle em até 30 segundos."
        elif kind == "saved" and self.pending == data["slot"]:
            self.expected = (data["slot"], data["code"])
            self.pending = "verify"
            self.deadline = now + 8
            self.message = "Gravação informada; conferindo o cadastro…"
            commands.append("matter esp rf status")
        elif kind == "learn_timeout" and self.pending in ("a", "b"):
            self.pending = None
            self.message = "Janela encerrada sem cadastro. Clique em Cadastrar para tentar novamente."
        elif kind == "rejected" and self.pending in ("a", "b"):
            self.message = "Código recusado (zero ou igual ao outro botão). Tente outro botão na janela atual."
        elif kind == "dispatch" and self.pending == data["action"]:
            self.pending = None
            self.message = ("Solicitação aceita pelo gateway; observe a resposta Matter e o LED."
                            if data["result"] == "ESP_OK" else "Falha no envio: " + data["result"])
        return event, commands

    def tick(self, now):
        if self.pending and now >= self.deadline:
            self.pending = None
            self.message = "Sem confirmação no prazo. Consulte o status; não foi presumido sucesso."

    def disconnect(self):
        self.pending = None
        self.status = None
        self.expected = None
        self.message = "Desconectado. Uma janela de aprendizado já aberta continua no ESP32 até expirar."
