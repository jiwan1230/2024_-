import json
import pandas as pd
import os

def flatten_dict(d, parent_key='', sep='_'):
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def json_to_csv(json_folder, csv_file):
    """
    JSON 폴더의 모든 JSON 파일을 CSV 파일로 변환합니다.

    Args:
        json_folder (str): JSON 파일이 포함된 폴더 경로
        csv_file (str): 변환된 데이터가 저장될 CSV 파일 경로
    """

    # 폴더 내 모든 JSON 파일 목록 가져오기
    json_files = [os.path.join(json_folder, f) for f in os.listdir(json_folder) if f.endswith('.json')]

    all_data = []

    for json_file in json_files:
        with open(json_file, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                # 데이터를 평탄화
                flat_data = flatten_dict(data)
                all_data.append(flat_data)
            except json.JSONDecodeError as e:
                print(f"JSON 파일 파싱 오류: {json_file} ({e})")
                continue

    if all_data:
        # 모든 평탄화된 데이터를 데이터프레임으로 변환
        df = pd.DataFrame(all_data)
        
        # CSV 파일로 저장 (UTF-8 인코딩 사용)
        df.to_csv(csv_file, index=False, encoding='utf-8-sig')
        print(f"CSV 파일이 성공적으로 생성되었습니다: {csv_file}")
    else:
        print("경고: 변환된 데이터가 없습니다.")

if __name__ == "__main__":
    # JSON 폴더 및 CSV 파일 경로 설정
    json_folder = "C:/Users/신짜완/Desktop/사전테스트-생육데이터.xlsx"
    csv_file = "C:/Users/신짜완/Desktop/사전테스트-생육데이터.csv"
    # JSON 폴더의 모든 JSON 파일을 CSV 파일로 변환
    json_to_csv(json_folder, csv_file)