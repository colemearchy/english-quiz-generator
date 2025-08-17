#!/bin/bash

# 가상환경 활성화
source venv/bin/activate

# Flask 서버 실행
echo "영어 단어 퀴즈 생성기를 시작합니다..."
echo "브라우저에서 http://localhost:8080 으로 접속하세요."
echo ""
python app.py