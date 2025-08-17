import os
import json
from typing import Dict, List, Optional

try:
    from anthropic import Anthropic
    ANTHROPIC_AVAILABLE = True
except ModuleNotFoundError:
    ANTHROPIC_AVAILABLE = False

class QuizGenerator:
    def __init__(self, api_key: Optional[str] = None):
        if api_key is None:
            api_key = os.environ.get("ANTHROPIC_API_KEY")

        if ANTHROPIC_AVAILABLE and api_key:
            print("정보: Anthropic API 클라이언트를 초기화합니다.")
            self.client = Anthropic(api_key=api_key)
            self.is_mock = False
        else:
            print("경고: 'anthropic' 라이브러리가 없거나 API 키가 설정되지 않았습니다. 데모용 목업 데이터로 실행합니다.\n")
            self.client = self._create_mock_client()
            self.is_mock = True

    def _create_mock_client(self):
        """실제 API 호출 없이 테스트할 수 있는 목업 클라이언트를 생성합니다."""
        class MockMessage:
            def __init__(self, text): self.text = text
        class MockContent:
            def __init__(self, text): self.content = [MockMessage(text=text)]
        class MockMessages:
            def create(self, **kwargs):
                mock_json = (
                    '{"english_word": "ubiquitous", "korean_meaning": "어디에나 있는, 아주 흔한", '
                    '"example_sentence_en": "With the rise of smartphones, the internet has become ubiquitous in our daily lives.", '
                    '"example_sentence_ko": "스마트폰의 부상으로, 인터넷은 우리 일상생활에서 어디에나 존재하게 되었습니다.", '
                    '"quiz_options": [{"option": "A", "text": "스마트폰 덕분에, 인터넷은 가끔씩만 사용 가능하게 되었습니다."}, '
                    '{"option": "B", "text": "스마트폰의 부상으로, 인터넷은 우리 일상생활에서 어디에나 존재하게 되었습니다."}, '
                    '{"option": "C", "text": "스마트폰이 사라지면서, 인터넷은 우리 삶에서 특별한 것이 되었습니다."}, '
                    '{"option": "D", "text": "스마트폰의 발전은 인터넷을 특정 장소에서만 쓸 수 있게 만들었습니다."}], '
                    '"correct_answer": "B"}'
                )
                return MockContent(mock_json)
        class MockAnthropic:
            messages = MockMessages()
        return MockAnthropic()

    def get_prompt_template(self) -> str:
        """Claude API에 전달할 프롬프트 템플릿입니다."""
        return """You are an expert English education content creator. Your task is to create a multiple-choice quiz set based on the given English word and its Korean meaning.

Please generate the output in a JSON format with the following structure:
{{
  "english_word": "The original English word.",
  "korean_meaning": "The original Korean meaning.",
  "example_sentence_en": "A natural and clear English example sentence using the word, suitable for an intermediate learner.",
  "example_sentence_ko": "An accurate Korean translation of the example sentence.",
  "quiz_options": [
    {{
      "option": "A",
      "text": "Correct Korean translation of the example sentence."
    }},
    {{
      "option": "B",
      "text": "A plausible but incorrect translation."
    }},
    {{
      "option": "C",
      "text": "Another plausible but incorrect translation."
    }},
    {{
      "option": "D",
      "text": "A translation that is grammatically correct but has a different meaning."
    }}
  ],
  "correct_answer": "The letter of the correct option (e.g., 'A')."
}}

Ensure the quiz options are shuffled so the correct answer is not always 'A'. The incorrect options should be subtly wrong to make the quiz challenging but fair.

Here is the word for today's quiz:
English Word: {english_word}
Korean Meaning: {korean_meaning}"""

    def create_quiz_set(self, eng_word: str, kor_meaning: str) -> Optional[Dict]:
        """주어진 단어로 퀴즈 세트를 생성하고 JSON(dict)을 반환합니다."""
        prompt = self.get_prompt_template().format(english_word=eng_word, korean_meaning=kor_meaning)
        print(f"--- '{eng_word}'에 대한 퀴즈 생성 요청 ---")
        try:
            message = self.client.messages.create(
                model="claude-3-sonnet-20240229",
                max_tokens=1024,
                messages=[{"role": "user", "content": prompt}]
            )
            response_text = message.content[0].text
            return json.loads(response_text)
        except Exception as e:
            print(f"퀴즈 생성 중 오류 발생: {e}")
            return None

def display_quiz(quiz_data: Dict) -> None:
    """생성된 퀴즈를 터미널에 보기 좋게 출력합니다."""
    if not quiz_data:
        print("퀴즈 데이터가 없어 출력할 수 없습니다.")
        return
    print("\n" + "="*50)
    print(f"오늘의 단어: {quiz_data['english_word']} ({quiz_data['korean_meaning']})")
    print("="*50)
    print("\n[영어 예문]")
    print(f"  {quiz_data['example_sentence_en']}")
    print("\n[문제] 위 예문의 올바른 한국어 번역을 고르세요.")
    for option in quiz_data['quiz_options']:
        print(f"  {option['option']}. {option['text']}")
    print(f"\n정답: {quiz_data['correct_answer']}")
    print("="*50 + "\n")

if __name__ == "__main__":
    # 1. API 키를 직접 입력하거나 환경변수를 설정하세요.
    # generator = QuizGenerator(api_key="YOUR_API_KEY_HERE")
    generator = QuizGenerator()

    # 2. 퀴즈를 생성할 단어 목록
    word_list = [
        {"eng": "ubiquitous", "kor": "어디에나 있는, 아주 흔한"},
        {"eng": "resilience", "kor": "회복력, 탄성"},
    ]

    # 3. 각 단어에 대해 퀴즈 생성 및 출력
    for word in word_list:
        quiz = generator.create_quiz_set(word["eng"], word["kor"])
        if quiz:
            display_quiz(quiz)