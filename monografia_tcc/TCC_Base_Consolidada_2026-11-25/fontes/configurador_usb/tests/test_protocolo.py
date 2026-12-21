import unittest
from protocolo import Session, parse_line


def status(a=14363809, b=14363810):
    return f"I (47792) rf_adapter: STATUS,a={a},b={b},frames=12,dispatches=3,lost_edges=0"


class ProtocolTests(unittest.TestCase):
    def test_status_with_prompt_and_ansi(self):
        kind, data = parse_line("\x1b[32m> " + status() + "\x1b[0m")
        self.assertEqual(kind, "status")
        self.assertEqual(data['a'], 14363809)

    def test_garbled_status_not_accepted(self):
        self.assertIsNone(parse_line(status() + "garbled"))
        self.assertIsNone(parse_line("matter esp rf status"))

    def test_done_is_not_confirmation(self):
        session = Session()
        session.begin("a", 0)
        session.receive("Done", 1)
        self.assertEqual(session.pending, "a")

    def test_learning_requires_save_and_readback(self):
        session = Session()
        self.assertEqual(session.begin("a", 0), "matter esp rf learn a")
        session.receive("I (1) rf_adapter: LEARN,a,timeout=30s", 1)
        self.assertIn("Pressione A", session.message)
        _, commands = session.receive("I (2) rf_adapter: LEARN_SAVED,a,14363809", 2)
        self.assertEqual(commands, ["matter esp rf status"])
        self.assertEqual(session.pending, "verify")
        session.receive(status(), 3)
        self.assertIsNone(session.pending)
        self.assertIn("A salvo: 14363809", session.message)

    def test_readback_mismatch_is_not_success(self):
        session = Session()
        session.begin("b", 0)
        session.receive("I (2) rf_adapter: LEARN_SAVED,b,14363810", 2)
        session.receive(status(b=123), 3)
        self.assertIn("NÃO confirmado", session.message)

    def test_wrong_slot_does_not_complete_learning(self):
        session = Session()
        session.begin("a", 0)
        session.receive("I (2) rf_adapter: LEARN_SAVED,b,14363810", 2)
        self.assertEqual(session.pending, "a")

    def test_rejection_then_timeout(self):
        session = Session()
        session.begin("a", 0)
        session.receive("W (2) rf_adapter: Codigo zero ou duplicado: cadastro recusado", 2)
        self.assertEqual(session.pending, "a")
        self.assertIn("recusado", session.message)
        session.receive("I (3) rf_adapter: LEARN_TIMEOUT", 30)
        self.assertIsNone(session.pending)
        self.assertIn("sem cadastro", session.message)

    def test_clear_requires_zero_readback(self):
        for a, expected in ((0, "excluído"), (1, "NÃO confirmada")):
            session = Session()
            session.begin("clear", 0)
            session.receive("Done", 1)
            self.assertEqual(session.pending, "clear")
            session.receive(status(a=a, b=0), 2)
            self.assertIn(expected, session.message)

    def test_local_timeout_unlocks_without_success(self):
        session = Session()
        session.begin("a", 0)
        session.tick(36)
        self.assertIsNone(session.pending)
        self.assertIn("Sem confirmação", session.message)

    def test_dispatch_not_physical_success(self):
        session = Session()
        session.begin("on", 0)
        session.receive("I (2) rf_adapter: DISPATCH,t_us=12,action=on,queue_result=ESP_OK", 2)
        self.assertIn("observe", session.message)
        self.assertEqual(parse_line("I (3) app_driver: Send command success")[0], "matter_success")

    def test_other_action_does_not_complete_request(self):
        session = Session()
        session.begin("off", 0)
        session.receive("I (2) rf_adapter: DISPATCH,t_us=12,action=on,queue_result=ESP_OK", 2)
        self.assertEqual(session.pending, "off")

    def test_disconnect_clears_stale_status(self):
        session = Session()
        session.receive(status(), 0)
        session.begin("b", 1)
        session.disconnect()
        self.assertIsNone(session.pending)
        self.assertIsNone(session.status)

    def test_concurrent_command_refused(self):
        session = Session()
        session.begin("a", 0)
        with self.assertRaises(ValueError):
            session.begin("clear", 1)


if __name__ == '__main__':
    unittest.main()
