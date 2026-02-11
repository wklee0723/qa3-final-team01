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

# ===== 학습 대시보드 (채은영) =====
class DashboardConstant:
    CLASSROOM_ID = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    STUDENT_ID = "8867256"
    INVALID_CLASSROOM_ID = "a6bd98a3-81ff-4e5d-ba9e-6c04c69581fc"
    INVALID_STUDENT_ID = "999999999"
    POLL_INTERVAL = 2 

# ===== 클래스 홈 (박예진) =====
class ClassHomeConstant :
    student_id = 8867150
    classroom_id = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    dt_start_ge = "2026-01-17T15:00:00.000Z"
    dt_start_le = "2026-03-14T14:59:59.999Z"
    invalid_student_id = 8888880
    invalid_classroom_id = "a6bd77a3-83cc-4a5b-ba9e-6c07c69592aa"
    ts = 1770626790391
    material_quiz_id = 54567654
    invalid_material_quiz_id = 54569488

    # filter_title=%25%25&sort_by=created_desc&skip=0&count=10
    filter_title = "%25%25"
    board_list_sort_by = "created_desc"
    board_list_skip = 0,
    board_list_count = 10



# ===== 게시판 (김나라) =====
class BoardConstant:
    classroom_id = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    article_id = "67214"
    comment_id = "38126"
    
    # 네거티브 테스트용 데이터
    invalid_article_id = "0" 
    non_existent_id = "99999999"

    #  목록 조회 설정 추가(2026.02.11 /김나라)
    filter_title = "%%"
    board_list_sort_by = "created_desc"
    board_list_skip = 0
    board_list_count = 10

#=======수업일정(김성호)============
class Schedule:
    classroom_id = "a6bd98a3-83ff-4e5d-ba9e-6c04c69592fc"
    dt_start_ge = "2026-01-17T15:00:00.000Z"
    dt_start_le = "2026-03-14T14:59:59.999Z"
    count =  40
    invalid_id = "ksh_invalid_test_999"