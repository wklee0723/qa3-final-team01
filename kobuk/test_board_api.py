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

# 2. [참조 명령어] 다른 폴더에 있는 팀원들의 설정을 가져옵니다.
pytest_plugins = ["api_automation.tests.conftest"]

# 3. 팀원들의 설정값 임포트
from api_automation.utils.config import BASE_REST_URL, ORG_NAME

@allure.feature("게시판 API")
@allure.story("게시글 상세 조회")
def test_get_board_article(api_client):
    """
    팀의 공용 ApiClient와 Config를 사용하는 최종 최적화 테스트
    """
    # 4. 404 에러 방지를 위한 정확한 article_id
    article_id = "8865719"
    
    # URL 조립: 서버 규격에 따라 끝에 슬래시(/)를 넣거나 뺍니다. 
    # image_5cfb60.png의 404 주소를 참고하여 규격을 맞췄습니다.
    url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/get/{article_id}/"
    
    with allure.step(f"게시글 {article_id} 상세 정보 요청"):
        # api_client.session을 사용하면 공통 헤더와 토큰이 자동으로 포함됩니다.
        response = api_client.session.get(url)

    with allure.step("응답 데이터 및 상태 코드 검증"):
        # 404가 발생하면 에러 메시지에 URL을 출력하여 확인하기 쉽게 합니다.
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