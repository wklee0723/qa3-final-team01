import pytest
from utils.api_client import ApiClient  # conftest.py에서 fixture가 ApiClient를 생성

CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
COURSE_ID = 768575


def test_get_classroom_courses_success(api_client):
    response = api_client.get_classroom_courses(CLASSROOM_ID)
    print(response.status_code)
    print(response.json())
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_course_by_id_success(api_client):
    response = api_client.get_course_by_id(COURSE_ID)
    print(response.status_code)
    print(response.json())
    assert response.status_code == 200
    assert isinstance(response.json(), dict)
