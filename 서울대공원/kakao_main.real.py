
from flask import Flask, request, jsonify
import pandas as pd
from eunjeon import Mecab

app = Flask(__name__)

# Mecab 형태소 분석기 초기화
mecab = Mecab()

# CSV 파일 로드
file_path = "통합_데이터.csv"
data = pd.read_csv(file_path)

# 키워드-응답 매핑 생성
keyword_response_map = {}
for _, row in data.iterrows():
    keyword = row['question']
    response = row['answer']
    keyword_response_map[keyword] = response

# 품사 태깅 및 키워드 추출 함수
def extract_keywords_mecab(sentence):
    tokens = mecab.pos(sentence)
    selected_keywords = [word for word, pos in tokens if pos in ["NNG", "NNP", "VV", "VA"]]
    return selected_keywords

# Flask 엔드포인트 정의
@app.route('/chatbot', methods=['POST'])
def chatbot():
    user_input = request.json.get('userRequest').get('utterance')
    keywords = extract_keywords_mecab(user_input)

    matched_responses = []
    for keyword in keywords:
        for map_keyword, response in keyword_response_map.items():
            if keyword in map_keyword:
                matched_responses.append(response)

    if matched_responses:
        return jsonify({
            "version": "2.0",
            "template": {
                "outputs": [
                    {"simpleText": {"text": matched_responses[0]}}
                ]
            }
        })
    else:
        return jsonify({
            "version": "2.0",
            "template": {
                "outputs": [
                    {"simpleText": {"text": "죄송해요, 제가 이해하지 못했어요. 다른 질문을 해 주시겠어요?"}}
                ]
            }
        })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
