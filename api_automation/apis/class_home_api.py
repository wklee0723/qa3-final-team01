"""
파일명: class_home_api.py
작성자: 박예진
작성일: 26/2/4
대분류: 클래스 홈 페이지에 필요한 API
"""

from utils.api_client import ApiClient
from utils.config import BASE_DASHBOARD_URL, BASE_CLASSROOM_URL, BASE_REST_URL, ORG_NAME



class ClassHomeAPI:
    def __init__(self, api_client: ApiClient):
        self.client = api_client  


    # 이름, 학습 진행률 가져오는 API
    # {{dashboard_url}}/student/8867150?classroom_id=a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc
    def get_name_and_learning_progress(self, student_id, classroom_id):
    
        url = f"{BASE_DASHBOARD_URL}/student/{student_id}"
        params = {
            "classroom_id": classroom_id
        }
        return self.client.session.get(url, params=params)
    
    # {{classroom_url}}/schedule?classroom_id=a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc&dt_start_ge=2026-01-17T15%3A00%3A00.000Z&dt_start_le=2026-03-14T14%3A59%3A59.999Z&count=40
    # 전체 일정을 가져오는 API
    def get_all_schedules(self, classroom_id, dt_start_ge, dt_start_le, count):
    
        url = f"{BASE_CLASSROOM_URL}/schedule"
        params = {
            "classroom_id": classroom_id,
            "dt_start_ge" : dt_start_ge,
            "dt_start_le" : dt_start_le,
            "count" :  count

        }

        headers = {
        "x-elice-org-name-short" : "qatrack"
    }
        return self.client.session.get(url, params=params, headers=headers)
    

    # {{rest_url}}/org/qatrack/material_quiz/get/?_ts=1770118293649&material_quiz_id=54569466
    # '이어서 학습' 가져오는 API
    def get_continue_learning(self,ts, material_quiz_id):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/material_quiz/get/"
        params = {
            "ts" : ts,
            "material_quiz_id" : material_quiz_id
        }
        return self.client.session.get(url, params=params)
    

    # {{classroom_url}}/classroom/a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc/article?filter_title=%25%25&sort_by=created_desc&skip=0&count=10
    # 클래스홈에서 '게시판 목록'을 가져오는 API
    def get_classhome_board_list(self,classroom_id,filter_title,board_list_sort_by,board_list_skip,board_list_count):
        url = f"{BASE_CLASSROOM_URL}/classroom/{classroom_id}/article"
        params = {
            "filter_title": filter_title,
            "sort_by": board_list_sort_by,     
            "skip": board_list_skip,           
            "count": board_list_count
        }
        return self.client.session.get(url, params=params)
    
    # {{rest_url}}/org/qatrack/lecture_page/get/?lecture_page_id=54179393
    # 클래스 홈 '오늘의 일정'에서 QR 체크인&체크아웃을 가져오는 API (지정된 시간 = 오전 9:50~10:10 & 오후 8:50~10:00)
    def get_classhome_qr_code(self,lecture_page_id):
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/lecture_page/get/"
        params = {
            "lecture_page_id" : lecture_page_id
        }
        return self.client.session.get(url, params=params)




    

    