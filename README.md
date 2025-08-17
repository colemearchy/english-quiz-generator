# 영어 단어 퀴즈 생성기

Claude API를 활용한 영어 단어 퀴즈 자동 생성 시스템입니다.

## 설치

```bash
# 1. 가상환경 생성
python3 -m venv venv

# 2. 가상환경 활성화
source venv/bin/activate  # Mac/Linux
# 또는
venv\Scripts\activate  # Windows

# 3. 패키지 설치
pip install -r requirements.txt
```

## 웹 서버 실행

### 방법 1: Python 스크립트로 실행
```bash
python3 start_server.py
```

### 방법 2: Shell 스크립트로 실행 (Mac/Linux)
```bash
./run.sh
```

### 방법 3: 직접 실행
```bash
source venv/bin/activate
python app.py
```

서버가 시작되면 브라우저에서 **http://127.0.0.1:8080** 으로 접속하세요.

## API 키 설정 (선택사항)

실제 Claude API를 사용하려면:

1. https://console.anthropic.com 에서 API 키 발급
2. 환경변수로 설정:
```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

API 키가 없어도 목업 데이터로 테스트 가능합니다.

## 사용법

### 1. CLI 버전
```bash
python quiz_generator.py
```

### 2. 웹 버전
1. 서버 실행 후 브라우저에서 http://127.0.0.1:8080 접속
2. 제공된 단어 목록에서 선택하거나 직접 입력
3. "퀴즈 생성하기" 버튼 클릭
4. 생성된 퀴즈 문제 풀기

## 출력 예시

```
--- 'ubiquitous'에 대한 퀴즈 생성 요청 ---

==================================================
오늘의 단어: ubiquitous (어디에나 있는, 아주 흔한)
==================================================

[영어 예문]
  With the rise of smartphones, the internet has become ubiquitous in our daily lives.

[문제] 위 예문의 올바른 한국어 번역을 고르세요.
  A. 스마트폰 덕분에, 인터넷은 가끔씩만 사용 가능하게 되었습니다.
  B. 스마트폰의 부상으로, 인터넷은 우리 일상생활에서 어디에나 존재하게 되었습니다.
  C. 스마트폰이 사라지면서, 인터넷은 우리 삶에서 특별한 것이 되었습니다.
  D. 스마트폰의 발전은 인터넷을 특정 장소에서만 쓸 수 있게 만들었습니다.

정답: B
==================================================
```

## 특징

- 자연스러운 예문 생성
- 그럴듯하지만 틀린 선택지 제공
- JSON 형식의 구조화된 데이터 반환
- API 키 없이도 목업 데이터로 테스트 가능