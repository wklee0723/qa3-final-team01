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

    def get_classroom_courses(self, classroom_id, skip=0, count=10):
        url = f"{BASE_CLASSROOM_URL}/classroom/{classroom_id}/course"

        params = {
            "skip": skip,
            "count": count,
        }

        return self.session.get(url, params=params)

    def get_course_by_id(self, course_id):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/course/get/"

        params = {
            "course_id": course_id
        }

        return self.session.get(url, params=params)
