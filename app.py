import json
import os
import streamlit as st

st.set_page_config(page_title="Firefighter Exam Practice", layout="centered")

@st.cache_data
def load_questions():
    path = "final_complete_firefighter_bank.json"
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return []

questions = load_questions()

st.title("🚒 Firefighter Apparatus Driver/Operator Exam Prep")
st.markdown("Practice questions based on the *Pumping and Aerial Apparatus Driver/Operator Handbook, 4th Edition*.")

if not questions:
    st.error("Could not find 'final_complete_firefighter_bank.json' in your repository.")
else:
    available_chapters = sorted(list(set(q.get("chapter") for q in questions if "chapter" in q)))
    
    st.sidebar.header("⚙️ Test Settings")
    selected_chapters = st.sidebar.multiselect(
        "Select Chapters to Test:",
        options=available_chapters,
        default=available_chapters
    )
    
    filtered_questions = [q for q in questions if q.get("chapter") in selected_chapters]
    st.sidebar.markdown(f"**Active Questions:** {len(filtered_questions)}")
    
    if not selected_chapters:
        st.warning("Please select at least one chapter from the sidebar.")
    else:
        if "q_index" not in st.session_state:
            st.session_state.q_index = 0
            st.session_state.answered = False
            st.session_state.user_choice = None

        if st.session_state.q_index >= len(filtered_questions):
            st.session_state.q_index = 0

        if len(filtered_questions) > 0:
            q = filtered_questions[st.session_state.q_index]
            
            st.markdown(f"### Chapter {q.get('chapter')} — Page {q.get('page')}")
            st.markdown(f"**Question {st.session_state.q_index + 1} of {len(filtered_questions)}**")
            st.markdown(f"#### {q.get('question')}")
            
            options = q.get("options", [])
            chosen_option = st.radio("Choose an option:", options, key=f"radio_{st.session_state.q_index}")
            
            if not st.session_state.answered:
                if st.button("Submit Answer", type="primary"):
                    st.session_state.answered = True
                    st.session_state.user_choice = chosen_option
                    st.rerun()
            else:
                correct_answer = q.get("answer")
                if st.session_state.user_choice == correct_answer:
                    st.success("✅ Correct!")
                else:
                    st.error(f"❌ Incorrect. The correct answer is: **{correct_answer}**")
                    
                st.markdown(f"**Rationale:** {q.get('correct_rationale')}")
                
                if st.button("Next Question ➡️"):
                    st.session_state.answered = False
                    st.session_state.user_choice = None
                    st.session_state.q_index += 1
                    st.rerun()
