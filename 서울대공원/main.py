import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# CSV 파일 읽기
file_path = "통합_데이터.csv"
data = pd.read_csv(file_path)

# 사용자 입력과 가장 유사한 질문 찾기 (상위 N개)
def find_top_matches(user_input, data, top_n=3):
    # 질문 리스트
    questions = data['question'].tolist()
    
    # TF-IDF 벡터화
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(questions + [user_input])  # 질문 목록 + 사용자 입력
    
    # 마지막 벡터(사용자 입력)와 나머지 벡터 간 유사도 계산
    cosine_sim = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
    similarity_scores = cosine_sim.flatten()
    
    # 유사도가 높은 상위 top_n 개 질문 추출 (임계치 없음)
    top_indices = similarity_scores.argsort()[-top_n:][::-1]  # 유사도 높은 순서대로 정렬
    top_questions = [(questions[i], similarity_scores[i]) for i in top_indices]
    
    return top_questions

# 사용자 입력 받기
user_input = input("\n질문을 입력하세요: ")

# 상위 3개의 유사한 질문과 유사도 가져오기
top_matches = find_top_matches(user_input, data)

if top_matches:
    print("\n입력한 질문과 유사한 질문 목록:")
    for i, (question, score) in enumerate(top_matches, 1):
        print(f"{i}. {question} (유사도: {score:.2f})")
    
    # 사용자에게 질문 선택
    try:
        question_choice = int(input("\n원하는 질문을 선택하세요 (숫자 입력): ")) - 1
        if 0 <= question_choice < len(top_matches):
            selected_question = top_matches[question_choice][0]
            matched_answer = data[data['question'] == selected_question]['answer'].iloc[0]
            print(f"\n선택한 질문: {selected_question}")
            print(f"답변: {matched_answer}")
        else:
            print("잘못된 입력입니다. 프로그램을 종료합니다.")
    except ValueError:
        print("숫자를 입력하세요. 프로그램을 종료합니다.")
else:
    print("\n적절한 질문을 찾을 수 없습니다. 다시 시도해 주세요.")
