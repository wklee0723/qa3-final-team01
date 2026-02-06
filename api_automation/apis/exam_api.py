'''
파일명 : exam_api.py
작성자 : 이원기 
대분류 : 
내용 : 부하테스트 관련 API
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    COURSE_ID = 768575
    lecture_id = 6658973
    material_quiz_id = 54716206
'''

from utils.api_client import ApiClient
from utils.config import BASE_CLASSROOM_URL, BASE_REST_URL, ORG_NAME, BASE_COURSE_URL, COMMON_HEADERS


class ExamApi:
    
    lecture_id = 6658973
    material_quiz_id = 54716206    
    
    def __init__(self, api_client: ApiClient):
        self.client = api_client  # ApiClient 인스턴스

    def get_course_sandbox(self, classroom_id, course_id):
        """
        SANDBOX 과목 조회
        """
        url = f"{BASE_CLASSROOM_URL}/classroom/{classroom_id}/course/{course_id}"
        return self.client.session.get(url)

    def get_check_exam_status(self, lecture_id):
        """
        시험 상태 체크
        """
        url = f"{BASE_COURSE_URL}/lecture/{lecture_id}/stats"
        params = {
            "elice_course_id": 768575
        }
        return self.client.session.get(url, params=params)

    def post_exam_reset(self, lecture_id):
        """
        1. 재응시
        """
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/lecture/test/reset/by_self/"
        data = {"lecture_id": lecture_id}
        return self.client.session.post(url, data=data)
    
    def post_exam_enter(self, lecture_id):
        """
        2. 테스트 시작하기 ENTER
        """
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/user/lecture/test/enter/"
        data = {"lecture_id": lecture_id}
        return self.client.session.post(url, data=data)
    
    def post_exam_start(self, lecture_id):
        """
        3. 테스트 시작하기 START
        """
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/user/lecture/test/start/"
        data = {"lecture_id": lecture_id}
        return self.client.session.post(url, data=data)
    
    def post_exam_add(self, material_quiz_id):
        """
        4. 테스트 제출
        """
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/material_quiz/response/add/"

        files = {
            "material_quiz_id": (None, str(material_quiz_id)),
            "answer": (None, "[0]")
        }
        return self.client.session.post(url, headers=COMMON_HEADERS, files=files)
    
    def post_exam_stop(self, lecture_id):
        """
        3. 테스트 종료 STOP
        """
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/user/lecture/test/stop/"
        data = {"lecture_id": lecture_id}
        return self.client.session.post(url, data=data)
    