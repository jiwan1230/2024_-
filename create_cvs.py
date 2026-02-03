import pandas as pd

# 샘플 데이터프레임 생성
data = {
    'ti_value': [36.0, 35.5, 36.2],
    'hi_value': [41, 42, 43],
    'Crops_id': ['C22_B02', 'C22_B03', 'C22_B04'],
    'measured_data': ['2021-08-26', '2021-08-27', '2021-08-28'],
    'stem_length': [15.5, 16.0, 16.2],
    'leaf_cnt': [10, 11, 12],
    'leaf_width': [5.1, 5.2, 5.3],
    'leaf_length': [7.2, 7.3, 7.4],
    'stem_thick': [0.5, 0.6, 0.7],
    'fr_weight': [100, 110, 120],
    'pl_value': [6.5, 6.6, 6.7],
    'ei_value': [1.2, 1.3, 1.4],
    'disease_name': [None, None, None]
}

df = pd.DataFrame(data)

# 절대 경로로 CSV 파일 저장
df.to_csv('C:/Users/신짜완/Desktop/DSC 기업애로기술 프로젝트/데이터/099.지능형 수직농장 통합 데이터(딸기)/01.데이터/1.Training/output.csv', index=False)