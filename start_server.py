#!/usr/bin/env python3
import subprocess
import sys
import os
import time

# 현재 디렉토리로 이동
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 가상환경 활성화
venv_python = os.path.join('venv', 'bin', 'python')

# 서버 시작 메시지
print("="*50)
print("영어 단어 퀴즈 생성기 서버를 시작합니다...")
print("="*50)
print("\n브라우저에서 다음 주소로 접속하세요:")
print("👉 http://127.0.0.1:8080")
print("\n종료하려면 Ctrl+C를 누르세요.\n")

try:
    # Flask 앱 실행
    subprocess.run([venv_python, 'app.py'])
except KeyboardInterrupt:
    print("\n\n서버를 종료합니다...")
    sys.exit(0)