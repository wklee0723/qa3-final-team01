import requests
import pytest
import allure
import json

@allure.feature("게시판 API 테스트")  # 기능을 구분하기 쉽게 이름을 바꿨습니다.
@allure.story("게시판 데이터 조회")
def test_get_board_detail():
    url = "https://api-rest.elice.io/org/qatrack/course/get/"
    params = {"course_id": "768575"}
    headers = {
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJfaWQiOjg4NjU3MTksIm5vbmNlIjoiUnIybzVHZ1pYT0pVUUp5aSIsImlhdCI6MTc2NzM0NjUwMCwiaXNzIjoiZWxpY2UtYWNjb3VudC1hcGkifQ.Kjwf7y_VAjn48gnRBjU9kcALHOaP_w1f7_cd2zUnUqI"
    }

    with allure.step("API 요청 전송"):
        response = requests.get(url, params=params, headers=headers)

    try:
        with allure.step("응답 코드 검증"):
            # 실패 시 에러 메시지와 함께 AssertionError 발생
            assert response.status_code == 200, f"상태 코드 에러: {response.status_code}"
    
    except AssertionError as e:
        # 실패 시 응답 본문을 리포트에 첨부 (스크린샷 대용)
        allure.attach(
            body=json.dumps(response.json(), indent=4, ensure_ascii=False),
            name="실패 응답 데이터 (Response Body)",
            attachment_type=allure.attachment_type.JSON
        )
        raise e 

    with allure.step("응답 데이터 확인"):
        allure.attach(
            body=response.text,
            name="정상 응답 데이터",
            attachment_type=allure.attachment_type.TEXT
        )