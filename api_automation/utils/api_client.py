import requests
from utils.config import (
    BASE_CLASSROOM_URL,
    BASE_REST_URL,
    COMMON_HEADERS,
    ORG_NAME,
)

class ApiClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(COMMON_HEADERS)