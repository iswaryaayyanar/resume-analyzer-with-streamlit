import streamlit as st

st.set_page_config(page_title="resume_analyzer")

st.title("AI RESUME CHECKER")

job = st.text_input("Enter the Job Role:")

uploaded_file = st.file_uploader("Upload Your Resume(only in txt):")

if st.button("Analyze"):
    if uploaded_file is not None:
        content = uploaded_file.read().decode("utf-8")

        word_count = len(content.split())

        skills = ['python','java','sql','llm','ai','cloud']

        matched = [skill for skill in skills if skill in content.lower()]

        st.subheader('Result after analyzation...')

        st.write(f'word count: {word_count}')
        st.write('matched skills',matched)

        if len(matched) > 2:
            st.success("Good Resume")
        else:
            st.warning("Need to develop more relevant skills for the job")
    else:
        st.error("No File Uploaded Please Check Your data")