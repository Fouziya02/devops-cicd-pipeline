
import unittest
from app import app

class FlaskAppTest(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)

    def test_health_status(self):
        response = self.client.get("/health")
        self.assertIn(b"healthy", response.data)

if __name__ == "__main__":
    unittest.main()

