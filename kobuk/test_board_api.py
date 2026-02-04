import os
import sys

# 1. [해결사] 파이썬이 'utils'를 찾을 때 'api_automation' 폴더 안을 먼저 뒤지게 합니다.
current_path = os.path.dirname(os.path.abspath(__file__)) # kobuk 폴더
root_path = os.path.dirname(current_path) # 최상위 폴더
api_path = os.path.join(root_path, "api_automation") # 팀원들 폴더

# 시스템 경로에 팀원들 폴더와 최상위 폴더를 모두 등록합니다.
sys.path.insert(0, root_path)
sys.path.insert(0, api_path)

import pytest
import allure
import json

# 2. 다른 폴더 conftest 참조
pytest_plugins = ["api_automation.tests.conftest"]

# 3. 설정값 임포트
from api_automation.utils.config import BASE_REST_URL, ORG_NAME


@allure.feature("게시판 API")
@allure.story("게시글 상세 조회")
# 1. api_client fixture를 인자로 받습니다 (자동 로그인 완료된 상태)
def test_get_board_article(api_client):
    """
    팀의 공용 ApiClient와 Config를 사용하는 최적화된 테스트
    """
    # 2. 고정된 값은 변수로 관리
    article_id = "8865719"
    
    # 3. 팀원들이 정의한 BASE_REST_URL과 ORG_NAME을 사용하여 URL 조립
    url = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/get/{article_id}/"
    
    with allure.step(f"게시글 {article_id} 상세 정보 요청"):
        # 4. api_client.session을 사용하면 COMMON_HEADERS가 자동으로 붙습니다.
        response = api_client.session.get(url)

    with allure.step("응답 데이터 검증"):
        assert response.status_code == 200
        
        data = response.json()
        allure.attach(
            body=json.dumps(data, indent=4, ensure_ascii=False),
            name="API Response",
            attachment_type=allure.attachment_type.JSON
        )
        
        # 5. 팀원들 스타일의 상세 검증 (Assertion)
        assert "article" in data, "응답에 'article' 필드가 없습니다."
        assert data["article"]["id"] == int(article_id)
        
        # 제목이 비어있지 않은지 확인 (팀원들 코드 스타일 반영)
        assert data["article"].get("title"), "게시글 제목이 비어있습니다."