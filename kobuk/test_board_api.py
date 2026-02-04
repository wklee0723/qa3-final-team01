import os
import sys
import pytest
import allure
import json

# 1. 경로 설정: 파이썬이 'api_automation'과 그 내부의 'utils'를 찾을 수 있게 합니다.
current_path = os.path.dirname(os.path.abspath(__file__))
root_path = os.path.dirname(current_path)
api_path = os.path.join(root_path, "api_automation")

# 시스템 경로 최상단에 추가하여 임포트 우선순위를 확보합니다.
sys.path.insert(0, root_path)
sys.path.insert(0, api_path)

# 2. 다른 폴더(api_automation)에 있는 conftest.py의 설정을 참조합니다.
pytest_plugins = ["api_automation.tests.conftest"]

# 3. 팀원들이 정의한 설정값들을 가져옵니다.
from api_automation.utils.config import BASE_REST_URL, ORG_NAME

@allure.feature("게시판 API")
@allure.story("게시글 상세 조회")
def test_get_board_article(api_client):
    """
    팀의 공용 ApiClient와 Config를 사용하는 최종 최적화 테스트
    """
    # 404 에러 방지를 위한 정확한 article_id (실제 존재하는 ID인지 확인 필요)
    article_id = "8865719"
    
    # URL 조립: /get/ 뒤에 슬래시(/) 유무에 따라 404가 발생할 수 있으므로 서버 규격에 맞춤
    url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/get/{article_id}/"
    
    with allure.step(f"게시글 {article_id} 상세 정보 요청"):
        # api_client.session을 사용하면 공통 헤더와 토큰이 자동으로 포함됩니다.
        response = api_client.session.get(url)

    with allure.step("응답 데이터 및 상태 코드 검증"):
        # 상세한 에러 메시지 출력을 위해 assert에 설명을 추가합니다.
        assert response.status_code == 200, f"요청 실패! 상태 코드: {response.status_code}, URL: {url}"
        
        data = response.json()
        allure.attach(
            body=json.dumps(data, indent=4, ensure_ascii=False),
            name="API Response Body",
            attachment_type=allure.attachment_type.JSON
        )
        
        # 데이터 구조 검증
        assert "article" in data, "응답 데이터에 'article' 필드가 없습니다."
        assert str(data["article"]["id"]) == article_id, "조회된 게시글 ID가 일치하지 않습니다."