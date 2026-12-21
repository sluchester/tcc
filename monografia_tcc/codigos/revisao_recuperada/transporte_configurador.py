"""Serial em thread separada: nenhum acesso a Tk fora da thread principal."""
import os
import queue
import threading


class SerialLink:
    def __init__(self, events, factory=None):
        self.events = events
        self.factory = factory
        self.outgoing = queue.Queue()
        self.stop = threading.Event()
        self.thread = None

    def start(self, port, baud):
        self.thread = threading.Thread(target=self._run, args=(port, baud), daemon=True)
        self.thread.start()

    def send(self, command):
        self.outgoing.put(command)

    def close(self):
        self.stop.set()

    def _run(self, port, baud):
        connection = None
        try:
            if self.factory is None:
                import serial
                factory = serial.Serial
            else:
                factory = self.factory
            connection = factory(port=None, baudrate=baud, timeout=0.1, write_timeout=1,
                                 **({"exclusive": True} if os.name == "posix" else {}))
            connection.dtr = False
            connection.rts = False
            connection.port = port
            connection.open()
            self.events.put(("connected", port))
            pending = bytearray()
            while not self.stop.is_set():
                try:
                    command = self.outgoing.get_nowait()
                except queue.Empty:
                    command = None
                if command is not None:
                    # Ctrl-U limpa eventual entrada incompleta deixada no console.
                    payload = ("\x15" + command + "\r").encode("ascii")
                    if connection.write(payload) != len(payload):
                        raise OSError("Escrita serial incompleta")
                    self.events.put(("sent", command))
                chunk = connection.read(4096)
                if chunk:
                    pending.extend(chunk)
                    while b"\n" in pending:
                        raw, _, pending = pending.partition(b"\n")
                        self.events.put(("line", raw.decode("utf-8", errors="replace").replace("\r", "")))
                    if len(pending) > 16384:
                        self.events.put(("line", "[Linha serial excessiva descartada; confira baud rate.]"))
                        pending.clear()
        except Exception as exc:
            self.events.put(("error", str(exc)))
        finally:
            if connection is not None:
                try:
                    connection.close()
                except Exception:
                    pass
            self.events.put(("closed", ""))
