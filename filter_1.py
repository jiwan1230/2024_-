import pandas as pd
import numpy as np

file_path = "C:/Users/신짜완/Desktop/DSC 기업애로기술 프로젝트/데이터/099.지능형 수직농장 통합 데이터(딸기)/01.데이터/data.xlsx"

try:
    # 엑셀 파일 열기
    excel_file = pd.ExcelFile(file_path)

    # 시트 이름 목록 불러오기
    sheet_names = excel_file.sheet_names

    # 시트 이름 출력
    print(sheet_names)

except Exception as e:
    # 오류 발생 시 메시지 출력
    print(f"오류 발생: {e}")
"""
sheet_names = ['images', 'environments', 'growth_index','etc_infor','annotations','licenses','categories']

# 시트별 데이터프레임 저장할 딕셔너리
sheet_data = {}

# 각 시트별 데이터 불러오기 및 필요한 열 선택
for sheet_name in sheet_names:
    # 시트별 데이터 불러오기
    sheet_data[sheet_name] = pd.read_excel(file_path, sheet_name=sheet_name)

    # 필요한 열 선택
    required_columns = ["ti_value", "hi_value", "Crops_id", "measured_data", "stem_length", "leaf_cnt", "leaf_width", "leaf_length", "stem_thick", "fr_weight", "pl_value", "ei_value"]

    # 선택된 열만 추출
    sheet_data[sheet_name] = sheet_data[sheet_name][required_columns]

# 시트별 데이터프레임 합치기
filtered_data = pd.concat(sheet_data.values(), ignore_index=True)

filtered_data.to_excel("filtered_data.xlsx", index=False)
"""