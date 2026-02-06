'''
파일명 : test_course.py
작성자 : 이원기 
대분류 : 
내용 : 학습과목 관련 API pytest
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    COURSE_ID = 768575
'''

import pytest
from utils.api_client import ApiClient
from apis.course_api import CourseApi
import allure



@pytest.fixture
def course_api(api_client):
    return CourseApi(api_client)

@allure.feature("학습과목 API")
class TestCourseFlow:
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    COURSE_ID = 768575

    # 학습과목 조회
    @allure.story("학습과목 조회")
    def test_get_classroom_courses_success(self, course_api):
        response = course_api.get_classroom_courses(self.CLASSROOM_ID, skip=0, count=20)
        assert response.status_code == 200
        

    # 클래스 정보 조회
    @allure.story("클래스 정보 조회")
    def test_get_course_by_id_success(self, course_api):
        response = course_api.get_course_by_id(self.COURSE_ID)
        assert response.status_code == 200
        
            
    # 엘리스 과목 조회
    @allure.story("엘리스 과목 조회")
    def test_get_elice_course_by_id(self, course_api):
        response = course_api.get_elice_course_by_id(self.COURSE_ID)
        assert response.status_code == 200
    
    
# # 재응시 POST
# def test_post_test_reset(course_api):
#     lecture_id = 6658973
#     response = course_api.post_test_reset(lecture_id)
    
#     assert response.status_code == 200
#     print(response.json())
    
    
# # 재응시 parametrize
# @pytest.mark.parametrize(
#     "lecture_id, expected_status",
#     [
#         (6658973, 200),   # 정상
#         (None, 400),      # lecture_id 없음
#         ("", 400),        # 빈 값
#         (66589731, 400)        # 긴 값
#     ]
# )
# def test_post_test_reset2(course_api, lecture_id, expected_status):
#     response = course_api.post_test_reset(lecture_id)
#     assert response.status_code == 200
    
#     print("HTTP status_code:", response.status_code)
#     result = response.json().get("_result", {})
#     print("RESULT status_code:", result.get("status_code"))
#     print("RESULT status:", result.get("status"))
#     assert expected_status == result.get("status_code")
