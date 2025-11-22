import streamlit as st
from assistant.agent import agent

st.title("💬 Grafana Smart Assistant")

question = st.text_input("Ask me about your alerts or run checks:")

if st.button("Send"):
    with st.spinner("Thinking…"):
        response = agent.run(question)
    st.markdown(response)
