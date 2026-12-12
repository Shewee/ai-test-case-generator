"""Streamlit screen for the test case generator."""
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from generator import generate, to_dataframe, to_excel

load_dotenv()
st.set_page_config(page_title="AI Test Case Generator", layout="wide")
st.title("AI Test Case Generator")
st.caption("Paste a user story with acceptance criteria. Use made-up data only.")

samples = {p.stem: p.read_text(encoding="utf-8") for p in sorted(Path("stories").glob("*.txt"))}
choice = st.selectbox("Start from a sample", ["(write my own)", *samples])
story = st.text_area("User story", value=samples.get(choice, ""), height=220)

if st.button("Generate test cases", type="primary"):
    try:
        with st.spinner("Generating..."):
            st.session_state.result = (story, generate(story))
    except Exception as error:
        st.session_state.pop("result", None)
        st.error(f"Could not generate test cases: {error}")

if "result" in st.session_state:
    generated_for, suite = st.session_state.result
    if generated_for != story:
        st.info("The story has changed. Click Generate to refresh the results.")
    st.subheader(f"{len(suite.test_cases)} test cases")
    st.dataframe(to_dataframe(suite), hide_index=True)
    if suite.open_questions:
        st.subheader("Open questions")
        for question in suite.open_questions:
            st.markdown(f"- {question}")
    st.download_button("Download Excel", to_excel(suite), "test_cases.xlsx")
