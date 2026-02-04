import sys
import os

# 현재 파일의 부모의 부모 폴더(루트)를 경로에 추가
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import requests
import allure
from api_automation.utils.config import BASE_REST_URL, COMMON_HEADERS, ORG_NAME


@allure.feature("게시판 API - 조회")
class TestBoardAPI:

    @allure.id("TC-BD-11")
    @allure.story("1. 게시판 접속 - 코스 정보 조회")
    def test_get_course_info(self):
        """TC-BD-11: 게시판 접속을 위한 코스 정보 조회 API 테스트"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/course/get/"
        params = {"course_id": "768575"}
        
        with allure.step("코스 정보 GET 요청"):
            response = requests.get(endpoint, headers=COMMON_HEADERS, params=params)
        
        # 상태 코드 및 기본 응답 검증
        assert response.status_code == 200, f"요청 실패: {response.text}"
        print(f"[DEBUG] Course Info: {response.json().get('title', 'No Title')}")

    @allure.id("TC-BD-12")
    @allure.story("2. 게시글 상세 조회")
    def test_get_board_article_detail(self):
        """TC-BD-12: 특정 게시물을 클릭했을 때 상세 데이터를 불러오는 API 테스트"""
        endpoint = f"{BASE_REST_URL}/org/{ORG_NAME}/board/article/get/"
        # 상세 조회를 위한 게시글 ID 설정
        params = {"board_article_id": "67162"}

        with allure.step(f"게시글 상세 정보 요청 (ID: {params['board_article_id']})"):
            response = requests.get(endpoint, headers=COMMON_HEADERS, params=params)

        # 상태 코드 및 게시글 제목 검증
        assert response.status_code == 200, f"요청 실패: {response.text}"
        print(f"[DEBUG] Article Detail: {response.json().get('title', 'No Title')}")