import pytest
import requests
import allure
from api_automation.utils.config import BASE_REST_URL, COMMON_HEADERS, ORG_NAME

@allure.feature("게시판 API")
@allure.story("코스 정보 조회")
def test_get_course_info():
    """
    게시판 접속을 위한 코스 정보 조회 API 테스트
    """
    # 1. 요청 설정
    # URL: https://api-rest.elice.io/org/qatrack/course/get/
    endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/course/get/"
    params = {
        "course_id": "768575"
    }
    
    # 2. API 호출 (config의 COMMON_HEADERS에 Bearer 토큰이 이미 포함되어 있음)
    with allure.step("코스 정보 GET 요청"):
        response = requests.get(
            endpoint, 
            headers=COMMON_HEADERS, 
            params=params
        )
    
    # 3. 검증
    with allure.step("응답 상태 코드 200 확인"):
        assert response.status_code == 200, f"요청 실패: {response.text}"
    
    with allure.step("응답 데이터 확인"):
        data = response.json()
        # 필요한 데이터 검증 로직 추가 (예: 코스 ID가 일치하는지 등)
        print(f"[DEBUG] Response: {data}")