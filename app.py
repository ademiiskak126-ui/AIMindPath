import streamlit as st
from datetime import datetime, timedelta

st.set_page_config(page_title="MindPath AI", page_icon="🧠", layout="centered")

# -----------------------------
# DATA STORAGE
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "goals" not in st.session_state:
    st.session_state.goals = []

if "future_messages" not in st.session_state:
    st.session_state.future_messages = []

# -----------------------------
# HEADER
# -----------------------------
st.title("🧠 MindPath AI")
st.subheader("AI for mental clarity, habits & future self")

st.markdown("---")

# -----------------------------
# CHAT AI
# -----------------------------
st.markdown("## 💬 AI Chat")

user_input = st.text_input("How are you feeling today?")

if st.button("Send"):
    if user_input:
        st.session_state.messages.append(("You", user_input))

        text = user_input.lower()

        if "sad" in text:
            response = "I'm here for you. Take one small step today."
        elif "stress" in text:
            response = "Break your tasks into small steps. You can do it."
        else:
            response = "I understand you. Tell me more."

        st.session_state.messages.append(("AI", response))

for role, msg in st.session_state.messages:
    st.write(f"**{role}:** {msg}")

# -----------------------------
# GOALS
# -----------------------------
st.markdown("---")
st.markdown("## 🎯 Goals / Habits")

goal = st.text_input("Add goal")

if st.button("Add"):
    if goal:
        st.session_state.goals.append(goal)

for i, g in enumerate(st.session_state.goals):
    st.write(f"✔ {g}")

# -----------------------------
# FUTURE MESSAGE
# -----------------------------
st.markdown("---")
st.markdown("## 💌 Message to Future You")

msg = st.text_area("Write message to future you")
days = st.number_input("Send after days", 1, 365, 30)

if st.button("Save"):
    date = datetime.now() + timedelta(days=int(days))
    st.session_state.future_messages.append((msg, date))
    st.success("Saved!")

for m, d in st.session_state.future_messages:
    st.write(f"📅 {d.date()} → {m}")

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.caption("MindPath AI 🚀")
