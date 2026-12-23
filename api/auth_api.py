import json

from api.base_api import BaseApi


class AuthApi(BaseApi):
    ENDPOINT = "/api"

    def register(self, email, password, username):
        return self.post(
            f"{self.ENDPOINT}/register",
            json={"email": email, "password": password, "username": username},
        )

    def login(self, email, password):
        return self.post(f"{self.ENDPOINT}/login",
                         json={"email": email, "password": password})

    def get_token(self, email, password):
        response = self.login(email, password)
        assert response.status_code == 200, (
            f"Expected 200, got {response.status_code}. "
            f"Body: {response.text}"
        )
        return json.loads(response.text)["token"]
