import unittest

from fastapi.testclient import TestClient
from backend.main import app
from backend.auth import require_user


class AccessTests(unittest.TestCase):

    def test_access(self):

        client = TestClient(app)

        body = {
            "area": 1000,
            "bedrooms": 2
        }

        # Test public health endpoint
        self.assertEqual(
            client.get("/health").status_code,
            200
        )

        # Test anonymous user
        self.assertEqual(
            client.post("/predict", json=body).status_code,
            401
        )

        # Simulate an authenticated user
        app.dependency_overrides[require_user] = lambda: "test_user"

        self.addCleanup(app.dependency_overrides.clear)

        # Test prediction with simulated user
        self.assertEqual(
            client.post("/predict", json=body).json(),
            {"price": 5400000}
        )