"""
파일명: board_actions_00.py
작성자: 김나라
작성일: 2026-02-06
대분류: 게시판 메뉴
목적: 게시판 사용자 액션(게시글 CUD, 댓글 CRUD, 좋아요 등) API 클래스
"""

import time
# 유승수 코치님 코드리뷰 피드백 반영 - 절대 경로 임포트 및 유코치님이 선호하는 상수 활용
from api_automation.utils.config import BASE_REST_URL, ORG_NAME, BoardConstant

class BoardActionsApi:
    def __init__(self, api_client):
        self.client = api_client  # conftest에서 제공하는 ApiClient 세션 사용

    def edit_article(self, payload):
        """게시글 등록 및 수정 (POST)"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/edit/"
        return self.client.session.post(url, data=payload)

    def create_test_article(self, classroom_id=None):
        """삭제 테스트 등을 위해 즉석에서 게시글을 생성"""
        # 하드코딩된 ID 대신 config의 값을 기본값으로 사용 (유승수 코치님 코드리뷰 피드백 반영)
        if classroom_id is None:
            classroom_id = BoardConstant.classroom_id
            
        payload = {
            "title": f"NARA_삭제테스트_{int(time.time())}",
            "content": "자동화 테스트용 게시글입니다.",
            "is_secret": "false",
            "classroom_id": classroom_id
        }
        return self.edit_article(payload)

    def add_article_like(self, article_id):
        """게시글 좋아요 추가"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/add/"
        return self.client.session.post(url, data={"board_article_id": article_id})

    def delete_article_like(self, article_id):
        """게시글 좋아요 취소"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/delete/"
        return self.client.session.post(url, data={"board_article_id": article_id})

    def edit_comment(self, payload):
        """댓글 작성 및 수정"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/edit/"
        return self.client.session.post(url, data=payload)

    def create_test_comment(self, article_id):
        """삭제 테스트 등을 위해 즉석에서 댓글을 생성"""
        payload = {"board_article_id": article_id, "content": "나나_삭제용 테스트 댓글"}
        return self.edit_comment(payload)

    def add_comment_like(self, article_id, comment_id):
        """댓글 좋아요 추가"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/like/add/"
        payload = {"board_article_id": article_id, "article_comment_id": comment_id}
        return self.client.session.post(url, data=payload)

    def delete_comment_like(self, article_id, comment_id):
        """댓글 좋아요 취소"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/like/delete/"
        payload = {"board_article_id": article_id, "article_comment_id": comment_id}
        return self.client.session.post(url, data=payload)

    def delete_article(self, article_id):
        """게시글 삭제"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/delete/"
        return self.client.session.post(url, data={"board_article_id": article_id})

    def delete_comment(self, article_id, comment_id):
        """댓글 삭제"""
        url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/comment/delete/"
        payload = {"board_article_id": article_id, "article_comment_id": comment_id}
        return self.client.session.post(url, data=payload)