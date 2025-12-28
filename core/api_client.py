import requests
from core.config import BASE_URL, TIMEOUT

class APIClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json"
        })

    def get(self, endpoint):
        return self.session.get(
            url=f"{BASE_URL}{endpoint}",
            timeout=TIMEOUT
        )

    def post(self, endpoint, payload):
        return self.session.post(
            url=f"{BASE_URL}{endpoint}",
            json=payload,
            timeout=TIMEOUT
        )