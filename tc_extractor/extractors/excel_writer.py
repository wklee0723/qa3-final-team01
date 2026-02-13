"""
엑셀 파일 작성 모듈

주요 개념:
- openpyxl: 파이썬에서 엑셀 파일(.xlsx)을 다루는 라이브러리
- Workbook: 엑셀 파일 전체
- Worksheet: 엑셀의 시트 (탭)
- Cell: 엑셀의 한 칸 (예: A1, B2)
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from typing import List, Dict


class ExcelWriter:
    """엑셀 작성 클래스  
    
    역할:
    - 테스트 케이스 데이터를 엑셀 형식으로 변환
    - 헤더 스타일 지정 (배경색, 글꼴 등)
    - 셀 너비, 높이 조정
    - 조건부 서식 (Pass는 초록, Fail은 빨강)
    
    사용 예:
        writer = ExcelWriter()
        writer.write(test_cases)
        writer.save('output.xlsx')
    """
    
    def __init__(self):
        """
        초기화 함수
        
        개념:
        - Workbook(): 새 엑셀 파일 생성
        - active: 첫 번째(활성화된) 시트 선택
        - title: 시트 이름 설정
        """
        self.wb = Workbook()  # 새 엑셀 파일 생성
        self.ws = self.wb.active  # 첫 번째 시트 선택
        self.ws.title = "테스트 케이스"  # 시트 이름 설정
    
    def write(self, test_cases: List[Dict]):
        """
        테스트 케이스 엑셀 작성
        
        과정:
        1. 헤더 행 작성 (1행)
        2. 데이터 행 작성 (2행부터)
        3. 스타일 적용 (색상, 정렬, 테두리)
        4. 열 너비, 행 높이 조정
        5. 첫 행 고정 (스크롤해도 헤더 보임)
        
        매개변수:
        - test_cases: 테스트 케이스 딕셔너리 리스트
          예: [{'NO': 'TC001', '대분류': '게시판', ...}, ...]
        """
        # 헤더 정의 (엑셀 첫 행)
        headers = [
            'NO', '대분류', '중분류', '기능', '테스트 시나리오',
            'Method', 'URL', 'URL(Path)', 'Query Params', 'Request Body',
            'Headers', '기대결과', '담당자', '실제결과',
            'Response(Header)', 'Response(Body)', '결과 상태'
        ]
        
        # 헤더 스타일 정의
        # PatternFill: 셀 배경색
        header_fill = PatternFill(
            start_color='4F4F4F',  # 어두운 회색
            end_color='4F4F4F', 
            fill_type='solid'  # 단색
        )
        
        # Font: 글꼴 스타일
        header_font = Font(
            bold=True,  # 굵게
            color='FFFFFF',  # 흰색
            size=11, 
            name='Arial'
        )
        
        # Alignment: 정렬
        header_align = Alignment(
            horizontal='center',  # 가로 중앙
            vertical='center',  # 세로 중앙
            wrap_text=True  # 텍스트 줄바꿈
        )
        
        # Border: 테두리
        thin_border = Border(
            left=Side(style='thin'),  # 왼쪽
            right=Side(style='thin'),  # 오른쪽
            top=Side(style='thin'),  # 위
            bottom=Side(style='thin')  # 아래
        )
        
        # 1행: 헤더 작성
        for col_idx, header in enumerate(headers, 1):  # 1부터 시작 (A=1, B=2, ...)
            cell = self.ws.cell(row=1, column=col_idx, value=header)
            cell.fill = header_fill  # 배경색 적용
            cell.font = header_font  # 글꼴 적용
            cell.alignment = header_align  # 정렬 적용
            cell.border = thin_border  # 테두리 적용
        
        # 2행부터: 데이터 작성
        for row_idx, tc in enumerate(test_cases, 2):  # 2부터 시작 (1행은 헤더)
            for col_idx, header in enumerate(headers, 1):
                # 딕셔너리에서 값 가져오기 (없으면 빈 문자열)
                value = tc.get(header, '')
                cell = self.ws.cell(row=row_idx, column=col_idx, value=value)
                
                # 셀 스타일 적용
                cell.alignment = Alignment(
                    vertical='top',  # 위쪽 정렬
                    wrap_text=True  # 텍스트 줄바꿈
                )
                cell.border = thin_border
                cell.font = Font(name='Arial', size=10)
                
                # 조건부 서식: 중요도에 따라 색상 변경
                # if header == '중요도' and 'P0' in str(value):
                #     cell.fill = PatternFill(
                #         start_color='FFB3B3',  # 연한 빨강
                #         end_color='FFB3B3', 
                #         fill_type='solid'
                #     )
                
                # 조건부 서식: 결과 상태에 따라 색상 변경
                if header == '결과 상태':
                    if value == 'Pass':
                        cell.fill = PatternFill(
                            start_color='C6EFCE',  # 연한 초록
                            end_color='C6EFCE', 
                            fill_type='solid'
                        )
                    elif value == 'Fail':
                        cell.fill = PatternFill(
                            start_color='FFC7CE',  # 연한 빨강
                            end_color='FFC7CE', 
                            fill_type='solid'
                        )
        
        # 열 너비 설정 (A부터 R까지)
        widths = {
            'A': 15,   # NO
            'B': 15,   # 대분류
            'C': 20,   # 중분류
            'D': 25,   # 기능
            'E': 20,   # 테스트 시나리오
            'F': 50,   # Method
            'G': 10,   # URL
            'H': 25,   # URL(Path)
            'I': 40,   # Query Params
            'J': 35,   # Request Body
            'K': 30,   # Headers
            'L': 25,   # 기대결과
            'M': 50,   # 담당자
            'N': 12,   # 실제결과
            'O': 30,   # Response(Header)
            'P': 20,   # Response(Body)
            'Q': 40,   # 결과 상태
        }
        
        for col, width in widths.items():
            self.ws.column_dimensions[col].width = width
        
        # 행 높이 설정
        self.ws.row_dimensions[1].height = 35  # 헤더 행
        for row in range(2, len(test_cases) + 2):
            self.ws.row_dimensions[row].height = 80  # 데이터 행
        
        # 첫 행 고정 (스크롤해도 헤더 보임)
        # 개념: freeze_panes = 'A2'는 1행까지 고정
        self.ws.freeze_panes = 'A2'
    
    def save(self, filepath: str):
        """
        엑셀 파일 저장
        
        매개변수:
        - filepath: 저장할 파일 경로 (예: 'test_case.xlsx')
        
        개념:
        - save(): Workbook을 파일로 저장
        """
        self.wb.save(filepath)