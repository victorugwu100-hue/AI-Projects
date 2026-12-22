
import streamlit as st
import requests

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="centered"
)

st.title("🔬 AI Research Assistant")
st.write("Your assistant for research and information processing.")

st.subheader("Ask an AI question")

question = st.text_area(
    "Enter your question",
    placeholder="What would you like to research?"
)

if st.button("Generate Answer"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating your answer..."):
            try:
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": "llama3.2",
                        "prompt": question,
                        "stream": False
                    },
                    timeout=120
                )

                response.raise_for_status()
                answer = response.json()["response"]

                st.subheader("AI Response")
                st.write(answer)

            except requests.exceptions.RequestException:
                st.error(
                    "Could not connect to Ollama. "
                    "Make sure Ollama is installed "
                    "and running with the llama3.2 model."
                )

st.divider()
st.caption("AI Research Assistant | Open-source project")
