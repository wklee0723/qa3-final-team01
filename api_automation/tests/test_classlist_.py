"""
파일명: test_classlist.py
작성자: 김성호
작성일: 26/2/9 최종수정일 0211
대분류: 클래스 홈 페이지
목적: 
- 학습현황 모든 목록 가져오기
- 학습현황 1~4페이지에 보이는 각 5개 요소 가져오기
"""
import pytest
import allure
import json
from apis.classlist_api import ClassList
from utils.constants import CLASSROOM_ID

@pytest.fixture
def class_list_api(api_client):
    return ClassList(api_client)

@allure.id("TC-CLH-01") #no
@allure.feature("클래스 홈 API 테스트")#중분류
@allure.story("학습 현황 정보 가져오기")#기능
@allure.title("api 요청해 모든 학습 현황 데이터 조회")#테스트 시나리오
def test_get_learning_status_structure(class_list_api):
    print("\n\n=== [정상] 모든 학습 현황 데이터 조회 및 구조 검증 시작 ===")
    
    # 1. API 호출 
    with allure.step("학습 현황 API 호출"):
        response = class_list_api.classlist_get_all_imformation(CLASSROOM_ID)
        allure.attach(f"Response Code: {response.status_code}", name="응답 코드", attachment_type=allure.attachment_type.TEXT)
    
    # 2. 기본 응답값 검증 (200 OK)
    with allure.step("응답 코드 및 기본 구조 검증"):
        assert response.status_code == 200, f"예상치 못한 상태 코드: {response.status_code}"
        data = response.json()
        assert isinstance(data, list)
        
        # 학습 제목 리스트 리포트에 첨부
        titles = [item['course']['title'] for item in data]
        allure.attach("\n".join(titles), name="조회된 강의 제목 목록", attachment_type=allure.attachment_type.TEXT)

    # 3. 데이터 세부 구조 검증 
    with allure.step("데이터 세부 필드 구조 검증"):
        if len(data) > 0:
            first_course = data[0]
            
            # 필수 필드 존재 여부 확인
            assert "course" in first_course
            assert "learning_progress" in first_course
            assert "test_score" in first_course
            
            course_info = first_course["course"]
            allure.attach(json.dumps(course_info, indent=4, ensure_ascii=False), name="첫 번째 강의 정보", attachment_type=allure.attachment_type.JSON)
            
            assert "id" in course_info
            assert "title" in course_info
            
            # 데이터와 일치하는지 샘플 검증
            if course_info["id"] == 759074:
                with allure.step("샘플 데이터(ID: 759074) 정보 일치 확인"):
                    assert "[3기] 오리엔테이션" in course_info["title"]


@allure.id("TC-CLH-02") #no
@allure.feature("클래스 홈 API 테스트")#중분류
@allure.story("학습 현황 정보 가져오기")#기능
@allure.title("offset의 값을 바꾸어 1~4페이지의 학습 현황 정보 가져오기")#테스트 시나리오
@pytest.mark.parametrize("offset, page_name", [
    (0, "1페이지"), 
    (5, "2페이지"), 
    (10, "3페이지"), 
    (15, "4페이지")
], ids=["1페이지", "2페이지", "3페이지", "4페이지"])
def test_get_learning_status_pagination(class_list_api, offset, page_name):
    # allure.dynamic을 사용해 각 파라미터별로 제목이 다르게 나오게 설정
    allure.dynamic.title(f"[정상] {page_name} 학습현황 목록 반환 테스트")
    
    count = 5
    
    with allure.step(f"{page_name} 데이터 요청 (offset: {offset}, count: {count})"):
        response = class_list_api.classlist_get_each_page_imformation(
            classroom_id= CLASSROOM_ID, 
            offset=offset, 
            count=count
        )
        assert response.status_code == 200
        data = response.json()

    with allure.step(f"{page_name} 데이터 개수 및 목록 검증"):
        if len(data) > 0:
            titles = [item['course']['title'] for item in data]
            # 리포트 상세 설명에 강의 목록 추가
            titles_str = "\n".join([f"{i+1}. {t}" for i, t in enumerate(titles)])
            allure.attach(titles_str, name=f"{page_name} 강의 목록", attachment_type=allure.attachment_type.TEXT)
            
            assert len(data) <= count
        else:
            allure.attach("데이터 없음", name=f"{page_name} 결과", attachment_type=allure.attachment_type.TEXT)
            print(f"⚠️ {page_name}에 데이터가 없습니다.")