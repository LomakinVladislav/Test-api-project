import requests
from utils.config import API_TOKEN


class BaseApi:
    BASE_URL = "http://185.240.103.201:8000"

    def __init__(self, token=API_TOKEN):
        self.session = requests.Session()
        if token:
            self.session.headers.update({"Authorization": f"Bearer {token}"})

    def get(self, endpoint, **kwargs):
        return self.session.get(f"{self.BASE_URL}{endpoint}", **kwargs)

    def post(self, endpoint, json=None, **kwargs):
        return self.session.post(
            f"{self.BASE_URL}{endpoint}",
            json=json,
            **kwargs
        )

    def delete(self, endpoint, id, **kwargs):
        return self.session.delete(f"{self.BASE_URL}{endpoint}/{id}", **kwargs)
