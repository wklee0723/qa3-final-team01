# tests/test_course_api.py
import pytest
from utils.api_client import ApiClient
from apis.course_api import CourseApi

CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
COURSE_ID = 768575

@pytest.fixture
def course_api(api_client):
    return CourseApi(api_client)


# 학습과목 조회
def test_get_classroom_courses_success(course_api):
    response = course_api.get_classroom_courses(CLASSROOM_ID, skip=0, count=20)
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    print(response.json())

# 클래스 정보 조회
def test_get_course_by_id_success(course_api):
    response = course_api.get_course_by_id(COURSE_ID)
    assert response.status_code == 200
    assert isinstance(response.json(), dict)
    print(response.json())
    
# 재응시 POST
def test_post_test_reset(course_api):
    lecture_id = 6658973
    response = course_api.post_test_reset(lecture_id)
    
    assert response.status_code == 200
    print(response.json())
