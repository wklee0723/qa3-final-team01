'''
파일명 : test_exam_flow.py
작성자 : 이원기 
대분류 : 
내용 : 부하테스트 관련 API pytest
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    COURSE_ID = 768575
    lecture_id = 6658973
    material_quiz_id = 54716206
'''

import pytest
from utils.api_client import ApiClient
from apis.exam_api import ExamApi
from utils.constants import CLASSROOM_ID, COURSE_ID, LECTURE_ID, LOAD_MATERIAL_QUIZ_ID
import allure



@pytest.fixture
def exam_api(api_client):
    return ExamApi(api_client)

@allure.epic("학습 과목")
@allure.feature("SANDBOX API")
class TestExamFlow:
    
    # CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    # COURSE_ID = 768575
    # lecture_id = 6658973
    # material_quiz_id = 54716206
    
    # SANDBOX 과목 조회
    @allure.id("TC-SS-04")
    @allure.story("SANDBOX 과목 조회")
    def test_get_course_sandbox(self, exam_api):
        response = exam_api.get_course_sandbox(CLASSROOM_ID, COURSE_ID)
        print(response.json())

    # 시험 상태 체크
    @allure.id("TC-SS-05")
    @allure.story("시험 상태 체크")
    def test_get_check_exam_status(self, exam_api):
        response = exam_api.get_check_exam_status(LECTURE_ID)
        print(response.json())
        
    # 재응시
    @allure.id("TC-SS-06")
    @allure.story("시험 응시 시나리오") # 시나리오별로 스토리 분리 가능
    @allure.title("1. 재응시") # 개별 테스트에 명확한 한글 이름 부여
    def test_post_reset(self, exam_api):
        response = exam_api.post_exam_reset(LECTURE_ID)
        status = response.json().get("_result", {}).get("status")
        assert status == "ok"
        #print(response.json())
        
    # 시작 enter
    @allure.id("TC-SS-07")
    @allure.story("시험 응시 시나리오")
    @allure.title("2. 시험 입장")
    def test_post_enter(self, exam_api):
        response = exam_api.post_exam_enter(LECTURE_ID)
        status = response.json().get("_result", {}).get("status")
        assert status == "ok"
        #print(response.json())
        
        
    # 시작 start
    @allure.id("TC-SS-08")
    @allure.story("시험 응시 시나리오")
    @allure.title("3. 시험 시작")
    def test_post_start(self, exam_api):
        response = exam_api.post_exam_start(LECTURE_ID)
        status = response.json().get("_result", {}).get("status")
        assert status == "ok"
        #print(response.json())
        
        
    # 제출
    @allure.id("TC-SS-09")
    @allure.story("시험 응시 시나리오")
    @allure.title("4. 시험 제출")
    def test_post_add(self, exam_api):
        response = exam_api.post_exam_add(LOAD_MATERIAL_QUIZ_ID)
        status = response.json().get("_result", {}).get("status")
        assert status == "ok"
        #print(response.json())
        

    # 종료
    @allure.id("TC-SS-10")
    @allure.story("시험 응시 시나리오")
    @allure.title("5. 시험 종료")
    def test_post_stop(self, exam_api):
        response = exam_api.post_exam_stop(LECTURE_ID)
        status = response.json().get("_result", {}).get("status")
        assert status == "ok"
        #print(response.json())    
    
