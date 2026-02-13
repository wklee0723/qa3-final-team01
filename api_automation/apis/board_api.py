"""
파일명 : board_api.py
작성자 : 김나라
작성일 : 2026-02-12
목적 : 게시판 조회 및 상세게시글 조회(다시 push)
constant : self.base_url, self.secret_path
"""
import requests
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(os.path.dirname(BASE_DIR))

class BoardApi:
    def __init__(self, auth_token=None):
        self.base_url = "https://api-rest.elice.io/org/qatrack/board"
        #self.secret_path = "api_automation/secrets/auth_root.json"
        self.secret_path = os.path.join(PROJECT_ROOT, "secrets", "auth_root.json")
        self.session = requests.Session()
        
        # 1. 인증 데이터 로드 및 적용
        self._load_and_apply_auth()

    def _load_and_apply_auth(self):        
        try:
            if not os.path.exists(self.secret_path):
                print(f"[WARN] {self.secret_path} 파일이 없습니다.")
                return

            with open(self.secret_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
                # 값 가져오기
                token = data.get("auth_token")
                e_key = data.get("elice_session_key")
                c_key = data.get("ch_session_key")

                
                if e_key:
                    self.session.cookies.set("eliceSessionKey", e_key, domain=".elice.io")
                if c_key:
                    self.session.cookies.set("ch-session-21195", c_key, domain=".elice.io")

                
                cookie_header = f"eliceSessionKey={e_key}; ch-session-21195={c_key}"
                
                auth_header = token if token and token.startswith("Bearer") else f"Bearer {token}"

                self.session.headers.update({
                    "Authorization": auth_header,
                    "Cookie": cookie_header,
                    "Content-Type": "application/json",
                    "Referer": "https://qatrack.elice.io/",
                    "Origin": "https://qatrack.elice.io",
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
                })
                
                print(f"[INFO] 테스트가 정상적으로 완료 되었습니다.")

        except Exception as e:
            print(f"[ERROR] 인증 데이터 적용 중 오류: {e}")

    def get_article_list(self, classroom_id, skip=0, count=20):
        url = f"{self.base_url}/article/list/"
        params = {"classroom_id": 768575, "organization_id": 4653, "board_id": 211, "offset": skip, "count": count}
        return self.session.get(url, params=params)

    def get_article_detail(self, article_id):
        url = f"{self.base_url}/article/get/"
        params = {"board_article_id": article_id}
        return self.session.get(url, params=params)

    def get_board_categories(self, classroom_id):
        url = f"{self.base_url}/category/list/"
        params = {"classroom_id": 768575}
        return self.session.get(url, params=params)