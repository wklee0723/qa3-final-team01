'''
파일명 : course_api.py
작성자 : 이원기 
대분류 : 
내용 : 학습과목 관련 API
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    COURSE_ID = 768575
    lecture_id = 6658973
'''

from utils.api_client import ApiClient
from utils.config import BASE_CLASSROOM_URL, BASE_REST_URL, ORG_NAME, BASE_COURSE_URL

class CourseApi:
    def __init__(self, api_client: ApiClient):
        self.client = api_client  # ApiClient 인스턴스

    def get_classroom_courses(self, classroom_id, skip=0, count=10):
        """
        특정 classroom의 course 목록 조회
        """
        url = f"{BASE_CLASSROOM_URL}/classroom/{classroom_id}/course"
        params = {
            "skip": skip,
            "count": count,
        }
        return self.client.session.get(url, params=params)

    def get_course_by_id(self, course_id):
        """
        특정 course 상세 조회
        """
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/course/get/"
        params = {"course_id": course_id}
        return self.client.session.get(url, params=params)
    
    def get_elice_course_by_id(self, course_id):
        """
        elice course 조회
        """
        url = f"{BASE_COURSE_URL}/course/{course_id}"
        params = {"elice_course_id": course_id}
        return self.client.session.get(url, params=params)
    
    def post_test_reset(self, lecture_id: int):
        """
        특정 lecture를 self reset (POST)
        POST https://api-rest.elice.io/org/{ORG_NAME}/lecture/test/reset/by_self/
        body: {"lecture_id": lecture_id}
        """
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/lecture/test/reset/by_self/"
        data = {"lecture_id": lecture_id}  # form-data
        response = self.client.session.post(url, data=data)
        return response
