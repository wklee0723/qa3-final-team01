"""
설정 관련 모듈

모듈 설명:
- settings: 경로 설정 및 매핑 정보
"""

from .settings import (
    TESTS_FOLDER,
    APIS_FOLDER,
    OUTPUT_DIR,
    BASE_FILENAME,
    TEST_TO_API_MAPPING
)

__all__ = [
    'TESTS_FOLDER',
    'APIS_FOLDER',
    'OUTPUT_DIR',
    'BASE_FILENAME',
    'TEST_TO_API_MAPPING'
]


