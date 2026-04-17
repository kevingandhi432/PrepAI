import streamlit as st
import requests

st.title("📚 AI Study Planner")

subject = st.text_input("Enter Subject")
days = st.number_input("Enter Days", 1, 30, 7)

if st.button("Generate Study Plan"):
    try:
        response = requests.post(
            "http://127.0.0.1:8000/generate",
            json={"subject": subject, "days": days},
            timeout=120
        )

        data = response.json()
        st.write(data)

        st.session_state.timetable = data.get("timetable", [])
        st.session_state.notes = data.get("notes", [])
        st.session_state.questions = data.get("questions", [])

        st.session_state.generated = True

        st.success("Study Plan Generated!")

    except Exception as e:
        st.error(f"Error: {e}")


# 👇 ADD THIS AT END
if "generated" in st.session_state and st.session_state.generated:

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("📅 View Timetable"):
            st.switch_page("pages/timetable.py")

    with col2:
        if st.button("📝 View Notes"):
            st.switch_page("pages/notes.py")

    with col3:
        if st.button("❓ View Questions"):
            st.switch_page("pages/questions.py")