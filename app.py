import streamlit as st
from pypdf import PdfReader
from google import genai

st.set_page_config(
    page_title="NoteGenius AI",
    page_icon="📚"
)

st.title("📚 NoteGenius AI")
st.subheader("Your Personal AI Study Assistant")

st.write("Upload your PDF notes and learn easily!")

uploaded_file = st.file_uploader(
    "Upload your PDF Notes",
    type=["pdf"]
)

if uploaded_file is not None:

    try:
        reader = PdfReader(uploaded_file)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""
            text += "\n"

        st.success("PDF uploaded successfully!")

        if text.strip():

            st.subheader("📖 Extracted Notes")

            st.text_area(
                "PDF Content",
                text,
                height=250
            )

            api_key = st.secrets["GEMINI_API_KEY"]
            client = genai.Client(api_key=api_key)

            # FEATURE 1: SUMMARY

            st.divider()
            st.subheader("🌟 Tamil + English Summary")

            if st.button("Generate Summary"):

                try:
                    prompt = (
                        "Summarize these study notes in "
                        "simple English and easy Tamil. "
                        "Include important points and definitions.\n\n"
                        + text[:12000]
                    )

                    with st.spinner("Preparing Summary..."):

                        response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=prompt
                        )

                    st.write(response.text)

                except Exception as e:
                    st.error(f"AI Error: {e}")

            # FEATURE 2: IMPORTANT QUESTIONS

            st.divider()
            st.subheader("📝 Important Questions Generator")

            if st.button("Generate Important Questions"):

                try:
                    question_prompt = (
                        "Generate important exam questions "
                        "from these study notes.\n"
                        "Give separate sections for:\n"
                        "1. 2 Marks Questions\n"
                        "2. 5 Marks Questions\n"
                        "3. 10 Marks Questions\n"
                        "Use simple English.\n\n"
                        + text[:12000]
                    )

                    with st.spinner("Generating Questions..."):

                        question_response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=question_prompt
                        )

                    st.write(question_response.text)

                except Exception as e:
                    st.error(f"AI Error: {e}")

            # FEATURE 3: MCQ QUIZ

            st.divider()
            st.subheader("🧠 MCQ Quiz Generator")

            if st.button("Generate MCQ Quiz"):

                try:
                    quiz_prompt = (
                        "Create 10 multiple choice questions "
                        "from these study notes. "
                        "Each question must have 4 options "
                        "(A, B, C, D). Give the correct answer "
                        "and a short explanation after each question. "
                        "Use simple English.\n\n"
                        + text[:12000]
                    )

                    with st.spinner("Preparing your MCQ Quiz..."):

                        quiz_response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=quiz_prompt
                        )

                    st.subheader("🎯 Your MCQ Quiz")
                    st.write(quiz_response.text)

                except Exception as e:
                    st.error(f"AI Error: {e}")

        else:
            st.warning("No readable text found in this PDF.")

    except Exception as e:
        st.error(f"PDF Error: {e}")