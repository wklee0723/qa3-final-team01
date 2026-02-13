"""
파일명 : board_actions_api.py
작성자 : 김나라
작성일 : 2026-02-12
목적 : 게시판 사용자 액션 (게시글/댓글/좋아요) API 검증(다시 push)
constant : self.base_url, self.classroom_id, self.secret_path
"""

import requests
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(BASE_DIR))

class BoardActionsApi:
    """purpose: 게시판 사용자 액션 (게시글/댓글/좋아요) API 검증"""

    def __init__(self, auth_token=None):
        self.base_url = "https://api-rest.elice.io/org/qatrack/board"
        #self.secret_path = "api_automation/secrets/auth_root.json"
        self.secret_path = os.path.join(PROJECT_ROOT, "secrets", "auth_root.json")
        self.classroom_id = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
        self.session = requests.Session()
        self._apply_authentication()

    def _apply_authentication(self):
        try:
            with open(self.secret_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.session.headers.update({
                    "Authorization": f"Bearer {data.get('auth_token')}" if not data.get('auth_token').startswith("Bearer") else data.get('auth_token'),
                    "Cookie": f"eliceSessionKey={data.get('elice_session_key')}; ch-session-21195={data.get('ch_session_key')}",
                    "Origin": "https://qatrack.elice.io",
                    "Referer": "https://qatrack.elice.io/"
                })
        except Exception as e:
            print(f"[ERROR] 인증 로드 실패: {e}")

    # --- 게시글 액션 ---
    def create_article(self, title, content):
        url = f"{self.base_url}/article/edit/"
        payload = {"classroom_id": self.classroom_id, "title": title, "content": content, "is_notice": "false", "is_secret": "false"}
        return self.session.post(url, data=payload)

    def update_article(self, article_id, title, content):
        url = f"{self.base_url}/article/edit/"
        payload = {"board_article_id": int(article_id), "classroom_id": self.classroom_id, "title": title, "content": content, "is_secret": "false"}
        return self.session.post(url, data=payload)

    def delete_article(self, article_id):
        url = f"{self.base_url}/article/delete/"
        return self.session.post(url, data={"board_article_id": int(article_id)})

    def add_article_like(self, article_id):
        return self.session.post(f"{self.base_url}/article/like/add/", data={"board_article_id": int(article_id)})

    def delete_article_like(self, article_id):
        return self.session.post(f"{self.base_url}/article/like/delete/", data={"board_article_id": int(article_id)})

    # --- 댓글 액션 ---
    def post_comment(self, article_id, content, comment_id=None):
        url = f"{self.base_url}/article/comment/edit/"
        # 댓글 작성은 board_article_id가 필요함
        payload = {"board_article_id": (None, str(article_id)), "content": (None, content)}
        if comment_id:
            payload["board_comment_id"] = (None, str(comment_id))
        return self.session.post(url, files=payload)

    def delete_comment(self, article_id, comment_id):
        url = f"{self.base_url}/article/comment/delete/"
        # 분석 결과: article_comment_id만 단독 전송 (multipart)
        return self.session.post(url, files={"article_comment_id": (None, str(comment_id))})

    def add_comment_like(self, article_id, comment_id):
        url = f"{self.base_url}/article/comment/like/add/"
        # 분석 결과: article_comment_id만 단독 전송 (multipart)
        return self.session.post(url, files={"article_comment_id": (None, str(comment_id))})

    def delete_comment_like(self, article_id, comment_id):
        url = f"{self.base_url}/article/comment/like/delete/"
        # 동일하게 article_comment_id만 전송
        return self.session.post(url, files={"article_comment_id": (None, str(comment_id))})