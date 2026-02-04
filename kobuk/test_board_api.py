import os
import sys
import pytest
import allure
import json

# 1. 경로 설정: 파이썬이 'api_automation' 내부의 'utils'를 찾을 수 있게 우선순위를 줍니다.
current_path = os.path.dirname(os.path.abspath(__file__)) # kobuk 폴더
root_path = os.path.dirname(current_path) # 최상위 폴더
api_path = os.path.join(root_path, "api_automation") # 팀원들 폴더

sys.path.insert(0, root_path)
sys.path.insert(0, api_path)

# 2. [참조 명령어] 다른 폴더(api_automation)에 있는 팀원들의 설정을 가져옵니다.
pytest_plugins = ["api_automation.tests.conftest"]

# 3. 팀원들의 설정값 임포트
from api_automation.utils.config import BASE_REST_URL, ORG_NAME

@allure.feature("게시판 API")
@allure.story("게시글 상세 조회")
def test_get_board_article(api_client):
    """
    팀의 공용 ApiClient와 실제 호출 로그(Query String)를 반영한 최종 코드
    """
    # 4. 개발자 도구(image_5d5d7b.jpg)에서 확인된 정확한 article_id
    article_id = "67196"
    
    # 5. [핵심 수정] 서버가 사용하는 쿼리 스트링(?board_article_id=...) 방식으로 변경
    # 개발자 도구의 Request URL 규격을 그대로 재현했습니다.
    url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/get/?board_article_id={article_id}"
    
    with allure.step(f"게시글 {article_id} 상세 정보 요청"):
        # api_client.session이 인증 토큰을 자동으로 처리합니다.
        response = api_client.session.get(url)

    with allure.step("응답 데이터 및 상태 코드 검증"):
        # 실패 시 로그 확인을 위해 URL과 상태 코드를 에러 메시지에 포함합니다.
        assert response.status_code == 200, f"요청 실패! 상태 코드: {response.status_code}, URL: {url}"
        
        data = response.json()
        allure.attach(
            body=json.dumps(data, indent=4, ensure_ascii=False),
            name="API Response Body",
            attachment_type=allure.attachment_type.JSON
        )
        
        # 데이터 구조 검증: 실제 응답에 'article' 필드가 있는지 확인
        assert "article" in data, "응답 데이터에 'article' 필드가 없습니다."