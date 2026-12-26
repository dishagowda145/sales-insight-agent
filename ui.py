import uuid, streamlit as st
from agent import ask

st.title("Sales Insight Agent")
st.caption("Demo on synthetic data")
st.session_state.setdefault("sid", str(uuid.uuid4()))
st.session_state.setdefault("chat", [])
for role, text in st.session_state.chat:
    st.chat_message(role).write(text)
if q := st.chat_input("Why did South sales drop in November?"):
    st.chat_message("user").write(q)
    with st.spinner("Analysing..."):
        a = ask(q, st.session_state.sid)
    st.chat_message("assistant").write(a)
    st.session_state.chat += [("user", q), ("assistant", a)]
