import streamlit as st
from google import genai
from google.genai import errors

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="centered"
)

st.title("🔬 AI Research Assistant")
st.write(
    "Your personal assistant for research, learning, "
    "and information processing."
)

st.info(
    "Enter your own Gemini API key to use the assistant. "
    "Your key is used for this session and is not saved by this app."
)

api_key = st.text_input(
    "Gemini API key",
    type="password",
    placeholder="Paste your API key here"
)

st.subheader("Ask a research question")
question = st.text_area(
    "Your question",
    placeholder="What would you like to understand or research?",
    height=150
)

if st.button("Generate answer", type="primary"):
    if not api_key.strip():
        st.warning("Please enter your Gemini API key.")
    elif not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner("Generating an answer..."):
                client = genai.Client(api_key=api_key.strip())
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=question.strip()
                )

            if response.text:
                st.subheader("AI response")
                st.markdown(response.text)
            else:
                st.warning("The model returned an empty response.")

        except errors.APIError as exc:
            st.error(
                "Gemini could not process the request. "
                "Check that your API key is valid and the model is available."
            )
            st.caption(f"API error: {exc.code} — {exc.message}")
        except Exception as exc:
            st.error("Something went wrong while generating the answer.")
            st.caption(str(exc))

st.divider()
st.subheader("About this project")
st.write(
    "AI Research Assistant is an early-stage open-source project "
    "exploring practical applications of artificial intelligence."
)
st.caption("Built with Python, Streamlit and the Google Gen AI SDK.")
