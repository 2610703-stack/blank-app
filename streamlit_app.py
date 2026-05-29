import streamlit as st

# 1. 앱 제목 설정
st.title("🧩 영단어 맞추기 퀴즈")
st.subheader("제시되는 단어 중 밑줄(_) 안에 들어갈 알파벳은 무엇일까요?")

# 2. 문제 데이터 정의
w = ["app__", "bana__", "o__nge"]
ans = ["le", "na", "ra"]

# 3. 퀴즈 진행을 위한 Form 생성
with st.form(key="quiz_form"):
    user_answers = []

    # 반복문을 통해 문제 출제 및 입력창 생성
    for i in range(len(w)):
        # 사용자에게 문제를 보여주고 입력을 받음
        que = st.text_input(f"{i+1}번 문제: {w[i]}", key=f"question_{i}")
        user_answers.append(que)

    # 정답 제출 버튼
    submit_button = st.form_submit_button(label="정답 확인하기")

# 4. 결과 판정
if submit_button:
    st.write("---")
    st.markdown("### 📢 채점 결과")

    score = 0
    for i in range(len(w)):
        # 사용자가 입력한 값과 정답 비교 (공백 제거 및 소문자 변환으로 정확도 높임)
        if user_answers[i].strip().lower() == ans[i]:
            st.success(f"⭕ {i+1}번 문제 ({w[i]}): 정답입니다!")
            score += 1
        else:
            st.error(f"❌ {i+1}번 문제 ({w[i]}): 틀렸습니다! (정답: {ans[i]})")

    # 최종 점수 표시
    st.info(f"총 {len(w)}문제 중 {score}문제를 맞추셨습니다!")