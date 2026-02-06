# tests/test_exam.py
import pytest
from utils.api_client import ApiClient
from apis.exam_api import ExamApi
import allure

CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
COURSE_ID = 768575
lecture_id = 6658973
material_quiz_id = 54716206

@pytest.fixture
def exam_api(api_client):
    return ExamApi(api_client)

@allure.feature("부하테스트 API")
# SANDBOX 과목 조회
@allure.story("SANDBOX 과목 조회")
def test_get_course_sandbox(exam_api):
    response = exam_api.get_course_sandbox(CLASSROOM_ID, COURSE_ID)
    print(response.json())

# 시험 상태 체크
@allure.story("시험 상태 체크")
def test_get_check_exam_status(exam_api):
    response = exam_api.get_check_exam_status(lecture_id)
    print(response.json())
    
# 재응시
@allure.story("재응시")
def test_post_reset(exam_api):
    response = exam_api.post_exam_reset(lecture_id)
    status = response.json().get("_result", {}).get("status")
    assert status == "ok"
    #print(response.json())
    
# 시작 enter
@allure.story("시험 입장")
def test_post_enter(exam_api):
    response = exam_api.post_exam_enter(lecture_id)
    status = response.json().get("_result", {}).get("status")
    assert status == "ok"
    #print(response.json())
    
    
# 시작 start
@allure.story("시험 시작")
def test_post_start(exam_api):
    response = exam_api.post_exam_start(lecture_id)
    status = response.json().get("_result", {}).get("status")
    assert status == "ok"
    #print(response.json())
    
    
# 제출
@allure.story("시험 제출")
def test_post_add(exam_api):
    response = exam_api.post_exam_add(material_quiz_id)
    status = response.json().get("_result", {}).get("status")
    assert status == "ok"
    #print(response.json())
    

# 종료
@allure.story("시험 종료")
def test_post_stop(exam_api):
    response = exam_api.post_exam_stop(lecture_id)
    status = response.json().get("_result", {}).get("status")
    assert status == "ok"
    #print(response.json())    
    
