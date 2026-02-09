"""
파일명: classlist_api.py
작성자: 김성호
작성일: 26/2/9
대분류: 클래스 홈 페이지
목적: 학습현황 API
"""
from utils.api_client import ApiClient
from utils.config import BASE_DASHBOARD_URL

class ClassList: 
    def __init__(self, api_client: ApiClient):
        self.client = api_client 

    def classlist_get_all_imformation(self,classroom_id):

        url = f"{BASE_DASHBOARD_URL}/student/8868170/course"
        params = {
        "classroom_id": classroom_id,
        "offset": 0,
        "count": 40 
    }
        return self.client.session.get(url, params=params)
    
    ##학습현황 1~4페이지 가져오기
    def classlist_get_each_page_imformation(self,classroom_id,offset,count):

        url = f"{BASE_DASHBOARD_URL}/student/8868170/course"
        params = {
        "classroom_id": classroom_id,
        "offset": offset,
        "count": count 
    }
        return self.client.session.get(url, params=params)

