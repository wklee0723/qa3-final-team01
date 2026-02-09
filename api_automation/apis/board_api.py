"""
파일명 : board_api.py
작성자 : 김나라
대분류 : 게시판 메뉴
목적 : 게시판 기본 조회(목록, 상세, 카테고리 등) API 클래스
상수 :
    BASE_REST_URL = "https://api-rest.elice.io"
    ORG_NAME = "qatrack"
"""

from api_automation.utils.config import BASE_REST_URL, ORG_NAME, BoardConstant

class BoardApi:
    def __init__(self, api_client):
        self.client = api_client 

    def get_article_list(self, classroom_id=None):
        """게시글 목록 조회 (GET)"""
        if classroom_id is None:
            classroom_id = BoardConstant.classroom_id
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/articles/"
        params = {"classroom_id": classroom_id}
        return self.client.session.get(url, params=params)

    def get_article_detail(self, article_id=None):
        """게시글 상세 조회 (GET)"""
        if article_id is None:
            article_id = BoardConstant.article_id
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/detail/"
        params = {"board_article_id": article_id}
        return self.client.session.get(url, params=params)

    def get_board_categories(self, classroom_id=None):
        """게시판 카테고리 목록 조회 (GET)"""
        if classroom_id is None:
            classroom_id = BoardConstant.classroom_id
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/categories/"
        params = {"classroom_id": classroom_id}
        return self.client.session.get(url, params=params)