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




        import pytest
import requests
import allure
from api_automation.utils.config import BASE_REST_URL, COMMON_HEADERS, ORG_NAME

# ... 기존 test_get_board_article_detail 코드 ...

@allure.feature("게시판 API")
@allure.story("게시글 좋아요")
def test_add_board_article_like():
    """
    특정 게시물의 좋아요 버튼을 클릭했을 때의 API 테스트 (POST, form-data)
    """
    # 1. 요청 설정
    # URL: https://api-rest.elice.io/org/qatrack/board/article/like/add/
    endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/like/add/"
    
    # form-data 형식의 데이터 준비
    payload = {
        "board_article_id": "67135"
    }

    # 2. API 호출 (POST 메서드 사용)
    with allure.step(f"게시글 좋아요 요청 (ID: {payload['board_article_id']})"):
        # requests.post에서 data= 인자를 사용하면 자동으로 multipart/form-data 또는
        # application/x-www-form-urlencoded 형식으로 전송됩니다.
        response = requests.post(
            endpoint,
            headers=COMMON_HEADERS,
            data=payload
        )

    # 3. 결과 검증
    with allure.step("응답 상태 코드 확인 (200 또는 201)"):
        # 보통 성공 시 200을 반환하지만, 생성 의미로 201을 줄 때도 있으므로 유연하게 체크합니다.
        assert response.status_code in [200, 201], f"요청 실패: {response.status_code}, {response.text}"

    with allure.step("응답 메시지 확인"):
        data = response.json()
        # 성공 여부를 나타내는 필드가 있다면 확인 (예: data['success'] == True)
        assert data is not None
        print(f"[DEBUG] Like Response: {data}")