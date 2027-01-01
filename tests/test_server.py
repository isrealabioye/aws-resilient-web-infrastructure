import importlib.util
from pathlib import Path
import json
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import urlopen

spec = importlib.util.spec_from_file_location('portfolio_health_service', Path(__file__).resolve().parents[1] / 'app' / 'server.py')
service = importlib.util.module_from_spec(spec)
spec.loader.exec_module(service)

class HealthServiceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = service.ThreadingHTTPServer(('127.0.0.1', 0), service.Handler)
        cls.worker = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()
        cls.url = f'http://127.0.0.1:{cls.server.server_port}'

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.worker.join(timeout=5)
        cls.server.server_close()

    def test_health_and_home(self):
        for path in ('/', '/healthz'):
            with self.subTest(path=path):
                with urlopen(self.url + path, timeout=3) as response:
                    self.assertEqual(response.status, 200)
                    self.assertEqual(json.load(response)['status'], 'ok')

    def test_unknown_path(self):
        with self.assertRaises(HTTPError) as response:
            urlopen(self.url + '/not-found', timeout=3)
        self.assertEqual(response.exception.code, 404)
