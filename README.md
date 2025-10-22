# geminiTOgmail
Gemini API를 활용한 AI 이메일 생성 및 검수 데모

# Gemini 메일 작성 도우미

이 프로젝트는 Google의 **Gemini API**를 이용해서,  
간단한 문장 입력만으로 이메일 초안을 자동으로 작성하고  
AI가 그 문장을 다시 검수해주는 프로그램입니다.

---

## 💡 기능 소개
1. 사용자가 문장 한 줄 입력 → 예: `교수님께 이번주 아파서 못간다고 메일보내`
2. Gemini가 그 내용을 바탕으로 실제 보낼 수 있을 만큼 자연스러운 메일을 작성
3. 생성된 메일을 다시 AI가 검수해서 점수와 피드백을 출력

---

## ⚙️ 실행 방법
1. 필요한 라이브러리 설치  
   ```bash
   pip install -r requirements.txt

2. .env 파일에 본인 Google API 키를 입력
   GOOGLE_API_KEY=여기에_본인_API키

3. 실행
