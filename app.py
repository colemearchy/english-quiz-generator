from flask import Flask, render_template, request, jsonify
from quiz_generator import QuizGenerator
import os

app = Flask(__name__)
generator = QuizGenerator()

# 샘플 단어 목록
WORD_LIST = [
    {"eng": "ubiquitous", "kor": "어디에나 있는, 아주 흔한"},
    {"eng": "resilience", "kor": "회복력, 탄성"},
    {"eng": "ephemeral", "kor": "일시적인, 수명이 짧은"},
    {"eng": "serendipity", "kor": "우연한 행운, 뜻밖의 발견"},
    {"eng": "paradigm", "kor": "패러다임, 사고의 틀"},
    {"eng": "pragmatic", "kor": "실용적인, 현실적인"},
    {"eng": "ambiguous", "kor": "애매한, 모호한"},
    {"eng": "meticulous", "kor": "꼼꼼한, 세심한"},
]

@app.route('/')
def index():
    return render_template('index.html', words=WORD_LIST)

@app.route('/generate_quiz', methods=['POST'])
def generate_quiz():
    data = request.json
    eng_word = data.get('eng_word')
    kor_meaning = data.get('kor_meaning')
    
    if not eng_word or not kor_meaning:
        return jsonify({'error': '단어와 의미를 모두 입력해주세요.'}), 400
    
    quiz = generator.create_quiz_set(eng_word, kor_meaning)
    
    if quiz:
        return jsonify(quiz)
    else:
        return jsonify({'error': '퀴즈 생성에 실패했습니다.'}), 500

@app.route('/add_word', methods=['POST'])
def add_word():
    data = request.json
    eng_word = data.get('eng_word')
    kor_meaning = data.get('kor_meaning')
    
    if not eng_word or not kor_meaning:
        return jsonify({'error': '단어와 의미를 모두 입력해주세요.'}), 400
    
    # 실제 서비스에서는 데이터베이스에 저장
    WORD_LIST.append({"eng": eng_word, "kor": kor_meaning})
    
    return jsonify({'success': True, 'word': {"eng": eng_word, "kor": kor_meaning}})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080, debug=True)