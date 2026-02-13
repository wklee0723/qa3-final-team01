import os
import json
import getpass


# ===== Project Root (반드시 최상단) =====
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)
# ===== CI 여부 판단 =====
IS_CI = os.getenv("CI") == "true"

# ===== 사용자 결정 =====
if IS_CI:
    AUTH_TOKEN = os.getenv("ELICE_AUTH_TOKEN")
    USER = os.getenv("USER", "ci_user")
else:
    # 로컬 개발자는 OS 계정명
    USER = getpass.getuser()

    AUTH_PATH = os.path.join(
        PROJECT_ROOT,
        "secrets",
        f"auth_{USER}.json"
    )

    if not os.path.exists(AUTH_PATH):
        raise FileNotFoundError(
            f"Auth file not found: {AUTH_PATH}\n"
            f"Create secrets/auth_{USER}.json"
        )

    with open(AUTH_PATH, "r", encoding="utf-8") as f:
        AUTH_TOKEN = json.load(f).get("auth_token")

# ===== 공통 검증 =====
if not AUTH_TOKEN:
    raise RuntimeError("AUTH_TOKEN is empty or not set")

__all__ = [
    "PROJECT_ROOT",
    "USER",
    "AUTH_TOKEN",
    "COMMON_HEADERS", "BoardConstant", "ORG_NAME",  # 쉼표 추가 (2026.02.11 /김나라)
    "BASE_CLASSROOM_URL", "BASE_REST_URL" # 쉼표 추가 (2026.02.11 /김나라)
]

print(f"[DEBUG] USER = {USER}")

# ===== 인증 / 조직 =====
ORG_NAME = "qatrack"

# ===== Base URLs =====
BASE_CLASSROOM_URL = "https://api-classroom.elice.io"
BASE_REST_URL = "https://api-rest.elice.io"
BASE_COURSE_URL = "https://api-course.elice.io"
BASE_DASHBOARD_URL = "https://api-dashboard.elice.io" 

# ===== 공통 헤더 =====
COMMON_HEADERS = {
    "accept": "*/*",
    "accept-language": "ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7",
    "authorization": f"Bearer {AUTH_TOKEN}",
    "origin": f"https://{ORG_NAME}.elice.io",
    "referer": f"https://{ORG_NAME}.elice.io/",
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
    "x-elice-org-name-short": f"{ORG_NAME}"
}
