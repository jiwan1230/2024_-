import pandas as pd
import json
import ast

def process_csv(input_file, output_file):
    # CSV 파일 읽기
    df = pd.read_csv(input_file)
    
    print("Original columns:")
    print(df.columns)

    # 'envrionments' 열에서 원하는 값 추출
    def extract_env_values(env_string):
        try:
            # 문자열을 리스트로 변환
            env_list = ast.literal_eval(env_string)
            # 첫 번째 딕셔너리만 사용 (여러 개가 있을 경우)
            env_dict = env_list[0] if env_list else {}
            return {
                'ti_value': env_dict.get('ti_value', ''),
                'hi_value': env_dict.get('hi_value', ''),
                'ci_value': env_dict.get('ci_value', ''),
                'ir_value': env_dict.get('ir_value', ''),
                'tl_value': env_dict.get('tl_value', ''),
                'ei_value': env_dict.get('ei_value', ''),
                'pl_value': env_dict.get('pl_value', '')
            }
        except Exception as e:
            print(f"Error parsing envrionments: {e}")
            return {'ti_value': '', 'hi_value': '', 'ei_value': '', 'pl_value': ''}

    # 'envrionments' 열에서 새로운 열 생성
    if 'envrionments' in df.columns:
        extracted_env = df['envrionments'].apply(extract_env_values)
        for key in ['ti_value', 'hi_value', 'ei_value', 'pl_value']:
            df[key] = extracted_env.apply(lambda x: x[key])
    else:
        print("Warning: 'envrionments' column not found")

    # 선택할 열 목록
    growth_columns = ['measured_date', 'stem_length', 'leaf_cnt', 'leaf_width', 'leaf_length', 'stem_thick', 'fr_weight']
    selected_columns = ['images_crops_id', 'ti_value', 'hi_value', 'ei_value', 'pl_value' ,'etc_infor_inform'] + growth_columns

    # 'growth_index_' 접두사 제거
    rename_dict = {f'growth_index_{col}': col for col in growth_columns}
    df = df.rename(columns=rename_dict)

    # 'etc_infor' 열 추가 (만약 필요하다면)
    if 'etc_infor' in df.columns:
        selected_columns.append('etc_infor')

    # 실제 존재하는 열만 선택
    existing_columns = [col for col in selected_columns if col in df.columns]
    
    print("Columns after processing:")
    print(df.columns)
    
    print("Selected columns:")
    print(existing_columns)

    # 선택한 열만 포함하는 새로운 데이터프레임 생성
    df_selected = df[existing_columns]

    # 결과 확인
    print("\nFirst few rows of the selected data:")
    print(df_selected.head())

    # 새로운 CSV 파일로 저장
    df_selected.to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f"\nProcessed data saved to: {output_file}")

if __name__ == "__main__":
    # 입력 CSV 파일 경로
    input_file = "C:/Users/신짜완/Desktop/DSC 기업애로기술 프로젝트/데이터/305.시설작물개체이미지 및 시설작물질병이미지/01-1.정식개방데이터/Validation/02.라벨링데이터/딸기_ver2.csv"
    
    # 출력 CSV 파일 경로
    output_file = "C:/Users/신짜완/Desktop/DSC 기업애로기술 프로젝트/데이터/305.시설작물개체이미지 및 시설작물질병이미지/01-1.정식개방데이터/Validation/02.라벨링데이터/딸기_ver2_fil.csv"
    
    # CSV 파일 처리
    process_csv(input_file, output_file)