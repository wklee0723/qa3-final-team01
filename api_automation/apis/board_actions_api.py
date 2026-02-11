"""
파일명: board_actions_api.py
작성자: 김나라
작성일: 2026-02-11
대분류: 게시판 액션 API
내용: 게시글/댓글의 생성, 수정, 삭제 및 좋아요 액션 API 정의
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    ARTICLE_ID = "67708"
    COMMENT_ID = "38535"
"""

import requests
from api_automation.utils.config import COMMON_HEADERS, BoardConstant

class BoardActionsApi:
    """
    purpose: 게시판 내 사용자 액션(CUD) 및 인터랙션 API 호출 담당
    constant: self.rest_host, self.headers
    """
    def __init__(self, api_client=None):
        # conftest.py의 피스처 대응을 위해 api_client 인자 유지
        self.api_client = api_client
        # 나라님의 board_api.py와 동일하게 api-rest 호스트 사용
        self.rest_host = "https://api-rest.elice.io"
        self.headers = COMMON_HEADERS

    # ---------------------------------------------------------
    # ✅ 게시글 관련 액션 (등록/수정/삭제)
    # ---------------------------------------------------------
    def edit_article(self, payload):
        """
        purpose: 게시글 등록 및 수정 (board_article_id 유무에 따라 동작)
        constant: payload
        """
        url = f"{self.rest_host}/org/qatrack/board/article/edit/"
        return requests.post(url, json=payload, headers=self.headers)

    def delete_article(self, article_id):
        """
        purpose: [실측] 게시글 삭제 액션 (끝자리 슬래시 및 api-rest 호스트 적용)
        constant: board_article_id
        """
        url = f"{self.rest_host}/org/qatrack/board/article/delete/"
        params = {"board_article_id": article_id}
        return requests.post(url, params=params, headers=self.headers)

    # ---------------------------------------------------------
    # ✅ 댓글 관련 액션 (등록/수정/삭제)
    # ---------------------------------------------------------
    def edit_comment(self, payload):
        """
        purpose: 댓글 등록 및 수정
        constant: payload
        """
        url = f"{self.rest_host}/org/qatrack/board/article/comment/edit/"
        return requests.post(url, json=payload, headers=self.headers)

    def delete_comment(self, article_id, comment_id):
        """
        purpose: [실측] 댓글 삭제 액션 (끝자리 슬래시 및 api-rest 호스트 적용)
        constant: board_article_id, article_comment_id
        """
        url = f"{self.rest_host}/org/qatrack/board/article/comment/delete/"
        params = {
            "board_article_id": article_id,
            "article_comment_id": comment_id
        }
        return requests.post(url, params=params, headers=self.headers)

    # ---------------------------------------------------------
    # ✅ 좋아요(Like) 관련 액션
    # ---------------------------------------------------------
    def add_article_like(self, article_id):
        """
        purpose: 게시글 좋아요 등록
        constant: board_article_id
        """
        url = f"{self.rest_host}/org/qatrack/board/article/like/add/"
        params = {"board_article_id": article_id}
        return requests.post(url, params=params, headers=self.headers)

    def delete_article_like(self, article_id):
        """
        purpose: 게시글 좋아요 취소
        constant: board_article_id
        """
        url = f"{self.rest_host}/org/qatrack/board/article/like/delete/"
        params = {"board_article_id": article_id}
        return requests.post(url, params=params, headers=self.headers)

    def add_comment_like(self, article_id, comment_id):
        """
        purpose: 댓글 좋아요 등록
        constant: board_article_id, article_comment_id
        """
        url = f"{self.rest_host}/org/qatrack/board/article/comment/like/add/"
        params = {
            "board_article_id": article_id,
            "article_comment_id": comment_id
        }
        return requests.post(url, params=params, headers=self.headers)

    def delete_comment_like(self, article_id, comment_id):
        """
        purpose: 댓글 좋아요 취소
        constant: board_article_id, article_comment_id
        """
        url = f"{self.rest_host}/org/qatrack/board/article/comment/like/delete/"
        params = {
            "board_article_id": article_id,
            "article_comment_id": comment_id
        }
        return requests.post(url, params=params, headers=self.headers)

    # ---------------------------------------------------------
    # ✅ 테스트 보조 기능
    # ---------------------------------------------------------
    def create_test_article(self):
        """
        purpose: 삭제 테스트 등을 위한 임시 게시글 생성
        constant: BoardConstant.classroom_id
        """
        payload = {
            "title": "테스트 게시글",
            "content": "본문",
            "classroom_id": BoardConstant.classroom_id
        }
        return self.edit_article(payload)

    def create_test_comment(self, article_id):
        """
        purpose: 삭제 테스트 등을 위한 임시 댓글 생성
        constant: article_id
        """
        payload = {
            "board_article_id": article_id,
            "content": "테스트 댓글"
        }
        return self.edit_comment(payload)