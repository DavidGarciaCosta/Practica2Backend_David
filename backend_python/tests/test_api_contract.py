import os
import sys
import unittest


os.environ["DATABASE_URL"] = "sqlite:///:memory:"
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient

import seed
from app.main import app


class ApiContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        seed.seed()
        cls.client = TestClient(app)
        admin_response = cls.client.post(
            "/api/login", json={"username": "admin", "password": "admin123"}
        )
        user_response = cls.client.post(
            "/api/login", json={"username": "user", "password": "user123"}
        )
        cls.admin_token = admin_response.json()["token"]
        cls.user_token = user_response.json()["token"]

    def auth(self, token):
        return {"Authorization": f"Bearer {token}"}

    def test_login_and_private_route_protection(self):
        self.assertEqual(
            self.client.post("/api/login", json={"username": "admin", "password": "bad"}).status_code,
            401,
        )
        self.assertEqual(self.client.get("/api/users").status_code, 401)
        self.assertEqual(self.client.get("/api/users", headers=self.auth(self.user_token)).status_code, 403)
        self.assertEqual(self.client.get("/api/users", headers=self.auth(self.admin_token)).status_code, 200)

    def test_product_crud_matches_frontend_contract(self):
        create_response = self.client.post(
            "/api/productos",
            data={
                "nombre": "Portatil IA",
                "categoria": "Ordenadores",
                "precio": "999.99",
                "activo": "true",
            },
            headers=self.auth(self.admin_token),
        )
        self.assertEqual(create_response.status_code, 201)
        product = create_response.json()
        self.assertIn("_id", product)
        self.assertEqual(product["nombre"], "Portatil IA")

        product_id = product["_id"]
        update_response = self.client.put(
            f"/api/productos/{product_id}",
            json={
                "nombre": "Portatil IA Pro",
                "categoria": "Ordenadores",
                "precio": 1199.5,
                "activo": False,
            },
            headers=self.auth(self.admin_token),
        )
        self.assertEqual(update_response.status_code, 200)
        self.assertFalse(update_response.json()["activo"])

        filter_response = self.client.get("/api/productos?active=false")
        self.assertEqual(filter_response.status_code, 200)
        self.assertTrue(any(item["_id"] == product_id for item in filter_response.json()))

        delete_response = self.client.delete(
            f"/api/productos/{product_id}", headers=self.auth(self.admin_token)
        )
        self.assertEqual(delete_response.status_code, 200)

    def test_user_crud_matches_frontend_contract(self):
        create_response = self.client.post(
            "/api/users",
            json={"username": "editor", "password": "edit1234", "role": "user"},
            headers=self.auth(self.admin_token),
        )
        self.assertEqual(create_response.status_code, 201)
        user = create_response.json()["user"]
        self.assertIn("_id", user)
        self.assertNotIn("password", user)

        user_id = user["_id"]
        update_response = self.client.put(
            f"/api/users/{user_id}",
            json={"username": "editor.admin", "role": "admin", "password": ""},
            headers=self.auth(self.admin_token),
        )
        self.assertEqual(update_response.status_code, 200)
        self.assertEqual(update_response.json()["role"], "admin")

        delete_response = self.client.delete(
            f"/api/users/{user_id}", headers=self.auth(self.admin_token)
        )
        self.assertEqual(delete_response.status_code, 200)

    def test_validation_errors_are_structured(self):
        response = self.client.post(
            "/api/productos",
            data={"nombre": "x", "categoria": "A", "precio": "-1", "activo": "true"},
            headers=self.auth(self.admin_token),
        )
        self.assertEqual(response.status_code, 422)
        self.assertIn("details", response.json())


if __name__ == "__main__":
    unittest.main()
