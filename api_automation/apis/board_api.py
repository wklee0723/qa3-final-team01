"""
파일명: board_api.py
작성자: 김나라
작성일: 2026-02-11
대분류: 게시판 메뉴
목적: 실측 URL 기반 경로 교정 및 테스트 대응 인자 확장
상수 : 
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    ARTICLE_ID = "67708"
    COMMENT_ID = "38535"
    OTHER_ARTICLE_ID = "67446"
    OTHER_COMMENT_ID = "38269"
"""

import requests
import json
from api_automation.utils.config import COMMON_HEADERS, BoardConstant

# [상수 정의]
CLASSROOM_ID = BoardConstant.classroom_id
ARTICLE_ID = "67708" 
COMMENT_ID = "38535"

class BoardApi:
    """
    purpose: 게시판 조회 API 호출 담당
    constant: classroom_host, rest_host, headers
    """
    def __init__(self, api_client=None):
        self.classroom_host = "https://api-classroom.elice.io"
        self.rest_host = "https://api-rest.elice.io"
        self.headers = COMMON_HEADERS

    def get_article_list(self, classroom_id=None, offset=0, count=10, filter_text=None):
        """
        purpose: [실측] 게시글 목록 조회 (검색 및 페이징 대응 - 2026.02.11)
        constant: cid, filter_text, offset, count
        """
        cid = classroom_id or CLASSROOM_ID
        url = f"{self.classroom_host}/classroom/{cid}/article"
        params = {
            "filter_title": f"%{filter_text}%" if filter_text else "%%",
            "sort_by": "created_desc",
            "skip": offset,
            "count": count
        }
        return requests.get(url, params=params, headers=self.headers)

    def get_article_detail(self, article_id=None):
        """
        purpose: [실측] 게시글 상세 조회
        constant: aid
        """
        aid = article_id or ARTICLE_ID
        url = f"{self.rest_host}/org/qatrack/board/article/get/"
        params = {"board_article_id": aid}
        return requests.get(url, params=params, headers=self.headers)

    def get_comment_list(self, article_id=None):
        """
        purpose: [실측] 게시글 내 댓글 목록 조회
        constant: aid
        """
        aid = article_id or ARTICLE_ID
        url = f"{self.rest_host}/org/qatrack/board/article/comment/list/"
        params = {
            "board_article_id": aid,
            "count": 5,
            "offset": 0,
            "sort_by": json.dumps({"key": "created_datetime", "order": "asc"})
        }
        return requests.get(url, params=params, headers=self.headers)