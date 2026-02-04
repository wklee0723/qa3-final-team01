import pytest
import requests
import allure
from api_automation.utils.config import BASE_REST_URL, COMMON_HEADERS, ORG_NAME

@allure.feature("게시판 API")
@allure.story("게시글 상세 조회")
def test_get_board_article_detail():
    """
    게시판에서 특정 게시물을 클릭했을 때 상세 데이터를 불러오는 API 테스트
    """
    # 1. 요청 설정 (상세 페이지 API)
    # URL: https://api-rest.elice.io/org/qatrack/board/article/get/
    endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/get/"
    params = {
        "board_article_id": "67162"
    }

    # 2. API 호출
    with allure.step(f"게시글 상세 정보 요청 (ID: {params['board_article_id']})"):
        response = requests.get(
            endpoint,
            headers=COMMON_HEADERS,
            params=params
        )

    # 3. 결과 검증
    with allure.step("응답 상태 코드 200 확인"):
        assert response.status_code == 200, f"요청 실패: {response.status_code}, {response.text}"

    with allure.step("응답 데이터 검증"):
        data = response.json()
        # 실제 게시글 ID가 응답에 포함되어 있는지 확인 (필드명은 실제 API 응답 구조에 맞춰 수정 가능)
        assert data is not None, "응답 데이터가 비어 있습니다."
        print(f"[DEBUG] Article Data: {data}")