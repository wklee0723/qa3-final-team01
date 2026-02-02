import os
import json

# 현재 파일(__file__) 기준이 아니라 프로젝트 루트 기준으로 잡기
# 'api_automation' 위가 프로젝트 루트
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
AUTH_PATH = os.path.join(PROJECT_ROOT, "secrets", "auth.json")

with open(AUTH_PATH, "r", encoding="utf-8") as f:
    auth_data = json.load(f)

AUTH_TOKEN = auth_data.get("auth_token")

# ===== 인증 / 조직 =====
ORG_NAME = "qatrack"

# ===== Base URLs =====
BASE_CLASSROOM_URL = "https://api-classroom.elice.io"
BASE_REST_URL = "https://api-rest.elice.io"

# ===== 공통 헤더 =====
COMMON_HEADERS = {
    "accept": "*/*",
    "accept-language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
    "authorization": f"Bearer {AUTH_TOKEN}",
    "origin": "https://qatrack.elice.io",
    "referer": "https://qatrack.elice.io/",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/144.0.0.0 Safari/537.36",
    "sec-ch-ua": '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-site",
    "priority": "u=1, i",
    "x-elice-org-name-short": "qatrack"
}
