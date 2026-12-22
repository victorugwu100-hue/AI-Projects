# AI Research Assistant

An early-stage open-source project exploring practical uses of generative AI for research, learning, and information processing.

## Current features

- Accepts a research question through a Streamlit interface.
- Sends the question to Google's Gemini API.
- Displays the generated response in the app.
- Lets each user enter their own Gemini API key in a password-style field.

## Requirements

- Python 3.10 or later
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/api-keys)

## Run locally

1. Clone this repository.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the app:

   ```bash
   streamlit run MAIN.PY
   ```

4. Open the local URL shown by Streamlit, enter your Gemini API key in the app, and submit a question.

## API key safety

Do not commit API keys, passwords, or other secrets to this repository. The app asks each user to enter their own key at runtime. Avoid sharing screenshots that reveal a key. Google API usage may be subject to quotas, billing, and regional/model availability.

## Project status

Early development. The project has not yet been independently tested or deployed as a public hosted application.

## Contributing

Issues, bug reports, documentation improvements, and pull requests are welcome. Please describe changes clearly and test them before submitting a pull request.
