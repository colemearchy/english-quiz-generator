from quiz_generator import QuizGenerator, display_quiz
import json

def main():
    # QuizGenerator 초기화
    generator = QuizGenerator()
    
    # 테스트할 단어 목록
    test_words = [
        {"eng": "ephemeral", "kor": "일시적인, 수명이 짧은"},
        {"eng": "serendipity", "kor": "우연한 행운, 뜻밖의 발견"},
        {"eng": "paradigm", "kor": "패러다임, 사고의 틀"},
    ]
    
    # 생성된 퀴즈를 저장할 리스트
    all_quizzes = []
    
    print("영어 단어 퀴즈 생성 프로그램")
    print("=" * 50)
    
    for word in test_words:
        print(f"\n'{word['eng']}' 단어로 퀴즈를 생성합니다...")
        quiz = generator.create_quiz_set(word["eng"], word["kor"])
        
        if quiz:
            all_quizzes.append(quiz)
            display_quiz(quiz)
            
            # 사용자 입력 시뮬레이션 (실제 구현 시 input() 사용)
            print("다음 퀴즈로 진행하려면 Enter를 누르세요...")
            print()
    
    # 모든 퀴즈를 JSON 파일로 저장
    with open("generated_quizzes.json", "w", encoding="utf-8") as f:
        json.dump(all_quizzes, f, ensure_ascii=False, indent=2)
    
    print(f"\n총 {len(all_quizzes)}개의 퀴즈가 생성되어 'generated_quizzes.json' 파일에 저장되었습니다.")

if __name__ == "__main__":
    main()