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
    "AUTH_TOKEN"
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


# ===== 학습 대시보드 (채은영) =====
CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
STUDENT_ID = "8867256"


<<<<<<< HEAD
# 김나라 2026.02.05
# ... (기존 팀원들의 코드: PROJECT_ROOT, IS_CI, USER, AUTH_TOKEN 결정 로직 유지) ...

# ===== [추가] 팀 통합 CI/CD를 위한 Fallback 로직 =====
# 만약 기존 로직에서 AUTH_TOKEN을 못 찾았거나, 
# 다른 팀원이 공통 변수(ELICE_AUTH_TOKEN)를 사용할 경우를 대비합니다.
if IS_CI and not os.getenv("ELICE_AUTH_TOKEN_WKLEE"):
    COMMON_CI_TOKEN = os.getenv("ELICE_AUTH_TOKEN")
    if COMMON_CI_TOKEN:
        AUTH_TOKEN = COMMON_CI_TOKEN
        # 헤더의 authorization 값도 새 토큰으로 갱신
        COMMON_HEADERS["authorization"] = f"Bearer {AUTH_TOKEN}"

# 누가 실행했는지 Allure 리포트나 로그에서 확인하기 위함
if IS_CI:
    USER = os.getenv("GITLAB_USER_LOGIN", USER)
=======
# ===== 클래스 홈 (박예진) =====
class ClassHomeConstant :
    student_id = 8867150
    classroom_id = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    dt_start_ge = "2026-01-17T15:00:00.000Z",
    dt_start_le = "2026-03-14T14:59:59.999Z",

>>>>>>> dev
