#!/usr/bin/env python3
import subprocess
import time
import webbrowser
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("="*50)
print("영어 단어 퀴즈 생성기 서버를 시작합니다...")
print("="*50)

# 가상환경의 Python으로 서버 시작
venv_python = os.path.join('venv', 'bin', 'python')
process = subprocess.Popen([venv_python, 'app.py'])

# 서버가 시작될 때까지 잠시 대기
time.sleep(2)

# 브라우저 자동 열기
url = "http://localhost:8080"
print(f"\n브라우저를 열고 있습니다: {url}")
webbrowser.open(url)

print("\n서버가 실행 중입니다.")
print("종료하려면 Ctrl+C를 누르세요.\n")

try:
    process.wait()
except KeyboardInterrupt:
    print("\n\n서버를 종료합니다...")
    process.terminate()