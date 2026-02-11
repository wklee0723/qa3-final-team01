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
from utils.constants import CLASSROOM_ID, COURSE_ID
import allure



@pytest.fixture
def course_api(api_client):
    return CourseApi(api_client)

@allure.epic("학습 과목")
@allure.feature("학습 과목 API")
class TestCourseFlow:
    #CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    #COURSE_ID = 768575

    # 학습과목 조회 parametrize   
    @pytest.mark.parametrize(
        "classroom_id, expected_status",
        [
            (CLASSROOM_ID, 200),    # 정상
            (None, 422),      # course_id 없음, 요청은 잘 만들어졌지만, 문법 오류로 인하여 따를 수 없습니다.
            ("", 404),        # 빈 값, Not Found
            (CLASSROOM_ID+"0000", 422) # 긴 값
        ]
    )
    # 학습과목 조회
    @allure.id("TC-SS-01")
    @allure.story("학습과목 조회")
    @allure.title("학습과목 조회 테스트 - {classroom_id} => {expected_status}")
    def test_get_classroom_courses_success(self, course_api, classroom_id, expected_status):
        response = course_api.get_classroom_courses(classroom_id, skip=0, count=20, )
        #print(response.json())
        print("학습과목 조회 HTTP STATUS_CODE:::::", response.status_code)
        assert response.status_code == expected_status
    
    
    
    # 클래스 정보 조회 parametrize   
    @pytest.mark.parametrize(
        "course_id, expected_status",
        [
            (COURSE_ID, 200),    # 정상
            (None, 400),      # course_id 없음
            ("", 400),        # 빈 값
            (COURSE_ID+"0000", 400) # 긴 값
        ]
    )
    # 클래스 정보 조회
    @allure.id("TC-SS-02")
    @allure.story("클래스 정보 조회")
    @allure.title("클래스 정보 조회 테스트 - {course_id} => {expected_status}")
    def test_get_course_by_id_success(self, course_api, course_id, expected_status):
        response = course_api.get_course_by_id(course_id)
        print("클래스 정보 조회 REUSLT STATUS_CODE:::::", response.json().get("_result", {}).get("status_code"))
        assert response.json().get("_result", {}).get("status_code") == expected_status
        
    
       
    # 엘리스 과목 조회 parametrize
    @pytest.mark.parametrize(
        "course_id, expected_status",
        [
            (COURSE_ID, 200),    # 정상
            (None, 422),      # course_id 없음, 요청은 잘 만들어졌지만, 문법 오류로 인하여 따를 수 없습니다.
            ("", 522),        # 빈 값,  Connection timed out
            (COURSE_ID+"0000", 500) # 긴 값, 서버가 처리 방법을 모르는 상황이 발생했습니다. 서버는 아직 처리 방법을 알 수 없습니다.
        ]
    )     
    # 엘리스 과목 조회
    @allure.id("TC-SS-01")
    @allure.story("엘리스 과목 조회")
    @allure.title("엘리스 과목 조회 테스트 - {course_id} => {expected_status}")
    def test_get_elice_course_by_id(self, course_api, course_id, expected_status):
        response = course_api.get_elice_course_by_id(course_id)
        print("엘리스 과목 조회 HTTP STATUS_CODE:::::", response.status_code)
        #print("REUSLT:", response.json())
        assert response.status_code == expected_status
        #print("RESULT status_code:", result.get("status_code"))
        #print("RESULT status:", result.get("status"))
        #assert expected_status == result.get("status_code")
    
    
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
