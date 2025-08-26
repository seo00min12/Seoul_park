import pandas as pd
from eunjeon import Mecab

# Mecab 형태소 분석기 초기화
mecab = Mecab()

# CSV 파일 로드
file_path = "통합_데이터.csv"
data = pd.read_csv(file_path)

# 키워드-응답 매핑 생성
keyword_response_map = {}
for _, row in data.iterrows():
    keyword = row['question']  # 질문을 키워드로 사용
    response = row['answer']   # 응답을 매핑
    keyword_response_map[keyword] = response

# 품사 태깅 및 키워드 추출 함수
def extract_keywords_mecab(sentence):
    tokens = mecab.pos(sentence)  # 형태소 분석 및 품사 태깅
    print(f"품사 태깅 결과: {tokens}")  # 분석 결과 출력

    # 선택할 품사: 명사(NNG, NNP), 동사(VV), 형용사(VA)
    selected_keywords = [word for word, pos in tokens if pos in ["NNG", "NNP", "VV", "VA"]]
    return selected_keywords

# 키워드 검색 및 응답 생성
def chatbot_response(user_input):
    # 입력 문장에서 키워드 추출
    keywords = extract_keywords_mecab(user_input)

    # 키워드 매핑에서 검색
    matched_responses = []
    for keyword in keywords:
        for map_keyword, response in keyword_response_map.items():
            if keyword in map_keyword:
                matched_responses.append((map_keyword, response))

    # 매칭된 응답 처리
    if matched_responses:
        if len(matched_responses) > 1:
            print("여러 질문이 매칭되었습니다. 질문을 선택해주세요:")
            for idx, (question, _) in enumerate(matched_responses, start=1):
                print(f"{idx}. {question}")
            try:
                choice = int(input("선택 (숫자 입력): ")) - 1
                if 0 <= choice < len(matched_responses):
                    return matched_responses[choice][1]
                else:
                    return "올바른 선택이 아닙니다. 다시 시도해주세요."
            except ValueError:
                return "숫자를 입력해주세요."
        else:
            # 매칭된 질문이 1개일 경우
            return matched_responses[0][1]

    # 기본 응답 (키워드에 매칭되지 않는 경우)
    return "죄송해요, 제가 이해하지 못했어요. 다른 질문을 해 주시겠어요?"

# 대화 루프
print("챗봇이 준비되었습니다. '종료'를 입력하면 대화가 종료됩니다.")
while True:
    user_input = input("사용자: ").strip()
    if user_input.lower() == "종료":
        print("챗봇: 대화를 종료합니다.")
        break

    response = chatbot_response(user_input)
    print(f"챗봇: {response}")
