import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Adaptive Diagnostic Engine", page_icon="🧠", layout="centered")

st.title("AI-Driven Adaptive Diagnostic Engine")
st.markdown("Test your **Machine Learning** knowledge with an adaptive quiz that adjusts to your level!")

# Initialize session state
if "session_id" not in st.session_state:
    st.session_state.session_id = None
    st.session_state.current_question = None
    st.session_state.theta = 0.0
    st.session_state.total_answered = 0
    st.session_state.correct_count = 0
    st.session_state.quiz_finished = False
    st.session_state.report = None

# --- START QUIZ ---
if st.session_state.session_id is None:
    st.markdown("---")
    st.markdown("### Ready to begin?")
    if st.button("Start Quiz", type="primary", use_container_width=True):
        res = requests.post(f"{API_URL}/session/start")
        data = res.json()
        st.session_state.session_id = data["session_id"]
        st.session_state.theta = data["current_theta"]
        st.rerun()

# --- QUIZ IN PROGRESS ---
elif not st.session_state.quiz_finished:

    # Show progress
    col1, col2, col3 = st.columns(3)
    col1.metric("Questions Answered", st.session_state.total_answered)
    col2.metric("Correct", st.session_state.correct_count)
    col3.metric("Ability Score", f"{st.session_state.theta:.2f}")

    st.markdown("---")

    # Fetch next question if we don't have one
    if st.session_state.current_question is None:
        res = requests.get(f"{API_URL}/next-question/{st.session_state.session_id}")
        data = res.json()

        if "message" in data:
            st.session_state.quiz_finished = True
            st.rerun()
        else:
            st.session_state.current_question = data

    question = st.session_state.current_question

    if question:
        st.subheader(f"Topic: {question['topic']}")
        st.markdown(f"**{question['text']}**")

        # Radio buttons for options
        selected = st.radio("Choose your answer:", question["options"], index=None, key=f"q_{question['question_id']}")

        col_submit, col_finish = st.columns(2)

        with col_submit:
            if st.button("Submit Answer", type="primary", use_container_width=True, disabled=selected is None):
                res = requests.post(f"{API_URL}/submit-answer", json={
                    "session_id": st.session_state.session_id,
                    "question_id": question["question_id"],
                    "answer": selected
                })
                result = res.json()

                st.session_state.theta = result["new_theta"]
                st.session_state.total_answered += 1

                if result["correct"]:
                    st.session_state.correct_count += 1
                    st.toast("Correct!", icon="✅")
                else:
                    st.toast("Incorrect!", icon="❌")

                # Clear current question to fetch next one
                st.session_state.current_question = None
                st.rerun()

        with col_finish:
            if st.button("Finish Quiz", use_container_width=True):
                st.session_state.quiz_finished = True
                st.rerun()

# --- QUIZ FINISHED / REPORT ---
else:
    st.markdown("---")
    st.subheader("Quiz Complete!")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Questions", st.session_state.total_answered)
    col2.metric("Correct Answers", st.session_state.correct_count)
    accuracy = (st.session_state.correct_count / st.session_state.total_answered * 100) if st.session_state.total_answered > 0 else 0
    col3.metric("Accuracy", f"{accuracy:.0f}%")

    st.markdown("---")

    # Show report
    if st.session_state.report is None and st.session_state.total_answered > 0:
        with st.spinner("Generating your personalized study plan..."):
            try:
                res = requests.get(f"{API_URL}/session/report/{st.session_state.session_id}", timeout=60)
                st.session_state.report = res.json()
            except Exception as e:
                st.error(f"Could not generate report: {e}")
                st.session_state.report = {"study_plan": "Report generation failed. Please check your LLM API key."}

    if st.session_state.report:
        st.subheader("Personalized Study Plan")
        st.markdown(st.session_state.report.get("study_plan", "No study plan available."))

    st.markdown("---")
    if st.button("Start New Quiz", type="primary", use_container_width=True):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
