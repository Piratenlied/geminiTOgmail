from google import genai
from dotenv import load_dotenv
import os
import importlib.metadata

# 🔧 환경 설정
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    print("[오류] .env 파일에서 GOOGLE_API_KEY를 찾을 수 없습니다.")
    exit()

# 🔍 설치 확인
try:
    version = importlib.metadata.version("google-genai")
    print(f"\n[디버깅] google-genai 버전: {version}")
except importlib.metadata.PackageNotFoundError:
    print("\n[경고] google-genai 라이브러리가 설치되지 않았습니다.")

# ✅ 클라이언트 초기화
client = genai.Client(api_key=API_KEY)

# 사용자 입력
user_input = input("보낼 내용을 입력하세요: ")

# 1️⃣ 메일 초안 생성
print("\n[Gemini 초안 생성 중...]")

prompt_generate = (
    "너는 대학생이며, 교수님께 메일을 작성하고 있다. "
    "주제는 다음과 같다: "
    f"'{user_input}' "
    "이 메일은 실제로 보낼 수 있을 정도로 자연스럽고 진심 어린 어조로 써야 한다. "
    "형식적인 문서체는 피하고, 공손하지만 사람 냄새 나는 문장을 써라. "
    "‘안녕하세요 교수님’으로 시작하고, 끝에는 ‘감사합니다.’로 마무리하라. "
    "메일 본문만 출력하라. (제목이나 예시, 설명문 금지)"
)

try:
    response_generate = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt_generate
    )

    email_text = response_generate.text.strip()
    print("\n--- 초안 ---\n")
    print(email_text)
    print("\n-------------\n")

    # 2️⃣ 문장 검수
    print("[Gemini 문장 검수 중...]")

    prompt_review = (
        "다음 이메일이 교수님께 보내는 메일로서 얼마나 자연스럽고 예의 바른지 "
        "0~100점으로 평가하고, 진심이 느껴지는지 여부를 짧게 설명해줘.\n\n"
        f"{email_text}"
    )

    response_review = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt_review
    )

    print("\n--- 검수 결과 ---\n")
    print(response_review.text.strip())
    print("\n-------------\n")

except Exception as e:
    print(f"\n[오류 발생] {e}")
