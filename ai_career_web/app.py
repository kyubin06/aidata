from flask import Flask, render_template, request
import joblib
import pandas as pd
from pathlib import Path

app = Flask(__name__)

MODEL_PATH = Path("model/career_model.pkl")
model = joblib.load(MODEL_PATH)

QUESTIONS = [
    ("math", "수학적 원리나 공식을 이해하고 이를 활용해 문제를 해결하는 것이 재미있다."),
    ("statistics", "통계 자료를 보고 수치의 의미나 변화 원인을 분석하는 것이 재미있다."),
    ("problem_solving", "복잡한 문제를 논리적으로 분석하고 해결 방법을 찾아가는 것을 좋아한다."),
    ("coding", "코딩을 직접 하면서 프로그램이나 AI 모델을 만들어보는 것이 재미있다."),
    ("coding", "내가 만든 코드나 AI 모델이 예상대로 작동하지 않을 때 원인을 찾아 수정하는 과정이 재미있다."),
    ("coding", "새로운 AI 기술을 직접 구현하거나 실제 프로그램에 적용해보고 싶다."),
    ("data_analysis", "많은 데이터에서 패턴이나 규칙을 찾아 의미 있는 정보를 발견하는 것이 재미있다."),
    ("data_analysis", "데이터를 분석한 결과를 바탕으로 어떤 결론이나 의사결정을 내리는 것에 관심이 있다."),
    ("computer_vision", "사진이나 영상 속 사물을 AI가 인식하고 분석하는 기술에 관심이 있다."),
    ("computer_vision", "자율주행, 얼굴·객체 인식, 의료 영상 분석 등 이미지·영상 AI 기술을 직접 만들어보고 싶다."),
    ("nlp", "ChatGPT와 같은 챗봇이나 생성형 AI가 사람의 언어를 이해하고 답변하는 원리에 관심이 있다."),
    ("nlp", "번역, 음성인식, 챗봇, 텍스트 생성 등 언어를 활용하는 AI 서비스를 만들어보고 싶다."),
    ("service_planning", "AI 기술을 활용해 사람들이 실제로 사용할 서비스를 기획하는 것에 관심이 있다."),
    ("service_planning", "새로운 아이디어를 생각하고 이를 실제 서비스나 프로젝트로 발전시키는 것을 좋아한다."),
    ("research", "이미 만들어진 AI 기술을 사용하는 것보다 새로운 AI 기술의 원리와 가능성을 깊이 탐구하고 실험해보고 싶다.")
]

RESULTS = {
    "AI_Engineer": {
        "name": "AI 엔지니어형",
        "eyebrow": "BUILD & SOLVE",
        "title": "AI를 직접 만들고 문제를 해결하는 사람",
        "desc": "코딩과 문제 해결에 대한 관심이 높고, AI 기술을 실제 프로그램에 구현해보는 데 강점을 보이는 유형입니다.",
        "keywords": ["코딩", "AI 모델 구현", "문제 해결"],
        "courses": ["기계학습", "딥러닝", "딥러닝실습", "인공지능문제해결및실습", "SW AI 종합설계"],
        "careers": ["AI 엔지니어", "머신러닝 엔지니어", "AI 개발자"],
        "path": ["1학년 · C프로그래밍·자료구조·인공지능 수학", "2학년 · 데이터분석개론·기계학습", "3학년 · 딥러닝·컴퓨터비전·자연어처리", "4학년 · 인공지능문제해결및실습·SW AI 종합설계"]
    },
    "Data_Scientist": {
        "name": "데이터 사이언티스트형",
        "eyebrow": "DATA & INSIGHT",
        "title": "데이터에서 의미를 찾아내는 사람",
        "desc": "통계와 데이터 분석에 대한 관심이 높으며, 데이터를 근거로 패턴을 발견하고 문제를 해석하는 데 강점을 보이는 유형입니다.",
        "keywords": ["통계", "데이터 분석", "의사결정"],
        "courses": ["확률 및 통계", "데이터분석개론", "데이터시각화", "기계학습", "시계열분석", "대용량데이터처리"],
        "careers": ["데이터 사이언티스트", "데이터 애널리스트", "BI 분석가"],
        "path": ["1학년 · 확률 및 통계·선형대수", "2학년 · 데이터분석개론·데이터시각화·기계학습", "3학년 · 데이터베이스·시계열분석·데이터마이닝", "4학년 · 데이터문제해결및실습"]
    },
    "Computer_Vision": {
        "name": "컴퓨터비전형",
        "eyebrow": "VISION & AI",
        "title": "이미지와 영상을 AI로 이해하는 사람",
        "desc": "이미지·영상 AI에 대한 관심이 높고, 시각 정보를 AI가 이해하고 분석하는 기술을 직접 다뤄보고 싶은 유형입니다.",
        "keywords": ["이미지·영상", "딥러닝", "컴퓨터비전"],
        "courses": ["영상처리", "기계학습", "딥러닝", "컴퓨터비전", "멀티모달AI"],
        "careers": ["컴퓨터비전 엔지니어", "AI 엔지니어", "멀티모달 AI 엔지니어"],
        "path": ["1학년 · C프로그래밍·인공지능 수학", "2학년 · 기계학습·기계학습실습·영상처리", "3학년 · 딥러닝·컴퓨터비전", "4학년 · 멀티모달AI"]
    },
    "NLP_Chatbot": {
        "name": "자연어처리·챗봇형",
        "eyebrow": "LANGUAGE & AI",
        "title": "언어를 이해하는 AI를 만드는 사람",
        "desc": "챗봇과 생성형 AI, 자연어처리 기술에 대한 관심이 높으며 언어를 활용한 AI 서비스를 만들어보고 싶은 유형입니다.",
        "keywords": ["자연어처리", "생성형 AI", "챗봇"],
        "courses": ["텍스트마이닝", "딥러닝", "자연어처리", "생성형AI", "멀티모달AI"],
        "careers": ["NLP 엔지니어", "AI 엔지니어", "생성형 AI 개발자"],
        "path": ["1학년 · C프로그래밍·웹 프로그래밍", "2학년 · 데이터분석개론·기계학습", "3학년 · 딥러닝·텍스트마이닝·자연어처리", "4학년 · 생성형AI·멀티모달AI"]
    },
    "AI_Service_Planner": {
        "name": "AI 서비스 기획형",
        "eyebrow": "IDEA & SERVICE",
        "title": "AI를 사람의 서비스로 연결하는 사람",
        "desc": "AI 기술을 실제 사용자가 경험하는 서비스로 연결하고, 아이디어를 프로젝트로 발전시키는 데 관심이 높은 유형입니다.",
        "keywords": ["서비스 기획", "아이디어", "프로젝트"],
        "courses": ["데이터분석개론", "데이터시각화", "인공지능문제해결및실습", "SW AI 종합설계", "Capstone디자인"],
        "careers": ["AI 서비스 기획자", "데이터 기반 서비스 기획자", "AI 스타트업 창업"],
        "path": ["1학년 · 프로그래밍·데이터 기초", "2학년 · 데이터분석개론·데이터시각화", "3학년 · 생성형AI·데이터베이스", "4학년 · 인공지능문제해결및실습·Capstone디자인"]
    },
    "AI_Researcher": {
        "name": "AI 연구자형",
        "eyebrow": "RESEARCH & DISCOVER",
        "title": "AI의 다음 가능성을 탐구하는 사람",
        "desc": "수학과 논리적 사고를 바탕으로 AI 기술의 원리와 새로운 가능성을 깊이 탐구하고 실험하는 데 관심이 높은 유형입니다.",
        "keywords": ["수학·통계", "알고리즘", "연구"],
        "courses": ["인공지능 수학", "고급 인공지능 수학", "기계학습", "딥러닝", "창의AI융합연구"],
        "careers": ["AI 연구원", "기업 R&D 연구원", "AI·데이터 대학원 진학"],
        "path": ["1학년 · 확률 및 통계·선형대수·인공지능 수학", "2학년 · 수치해석·기계학습", "3학년 · 딥러닝·강화학습", "4학년 · 창의AI융합연구·SW AI 종합설계"]
    }
}

def build_features(values):
    # 같은 성향을 묻는 문항은 평균하여 모델 입력값으로 변환
    grouped = {}
    for idx, (feature, _) in enumerate(QUESTIONS, start=1):
        grouped.setdefault(feature, []).append(values[f"q{idx}"])
    return {feature: sum(scores) / len(scores) for feature, scores in grouped.items()}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/test")
def test():
    return render_template("test.html", questions=QUESTIONS)

@app.route("/result", methods=["POST"])
def result():
    values = {}
    for i in range(1, 16):
        raw = request.form.get(f"q{i}")
        if raw not in {"1", "2", "3", "4", "5"}:
            return "모든 문항에 응답해주세요.", 400
        values[f"q{i}"] = int(raw)

    feature_values = build_features(values)
    X = pd.DataFrame([feature_values], columns=model.feature_names_in_)

    predicted = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]
    scores = sorted(
        [(RESULTS[c]["name"], round(float(p) * 100, 1), c) for c, p in zip(model.classes_, probabilities)],
        key=lambda x: x[1],
        reverse=True
    )

    return render_template(
        "result.html",
        result=RESULTS[predicted],
        predicted=predicted,
        scores=scores,
        feature_values=feature_values
    )

if __name__ == "__main__":
    app.run(debug=True)
