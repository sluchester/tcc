"""Integração com pseudo-terminal Linux; não representa teste no ESP32."""
import os
import queue
import select
import time
import unittest
from transporte import SerialLink


@unittest.skipUnless(os.name == 'posix', 'Pseudo-terminal requer POSIX')
class TransportTests(unittest.TestCase):
    def test_serial_split_reads_command_and_disconnect(self):
        import pty
        master, slave = pty.openpty()
        events = queue.Queue()
        link = SerialLink(events)
        try:
            link.start(os.ttyname(slave), 115200)
            self.assertEqual(events.get(timeout=3)[0], 'connected')
            link.send('matter esp rf status')
            self.assertEqual(events.get(timeout=3), ('sent', 'matter esp rf status'))
            self.assertTrue(select.select([master], [], [], 3)[0])
            self.assertEqual(os.read(master, 1024), b'\x15matter esp rf status\r')
            # A leitura deve manter bytes UTF-8 e linha incompletos entre chunks.
            os.write(master, b'I (1) rf_adapter: LEARN_')
            time.sleep(0.15)
            os.write(master, b'SAVED,a,14363809\r\n')
            self.assertEqual(events.get(timeout=3), ('line', 'I (1) rf_adapter: LEARN_SAVED,a,14363809'))
            os.close(master)
            master = None
            self.assertEqual(events.get(timeout=3)[0], 'error')
            self.assertEqual(events.get(timeout=3)[0], 'closed')
            link.thread.join(timeout=3)
            self.assertFalse(link.thread.is_alive())
        finally:
            link.close()
            if master is not None:
                os.close(master)
            os.close(slave)

    def test_invalid_port_closes_cleanly(self):
        events = queue.Queue()
        link = SerialLink(events)
        link.start('/porta-inexistente-gateway-test', 115200)
        self.assertEqual(events.get(timeout=3)[0], 'error')
        self.assertEqual(events.get(timeout=3)[0], 'closed')
        link.thread.join(timeout=3)


if __name__ == '__main__':
    unittest.main()
