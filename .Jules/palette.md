## 2025-05-15 - [Streamlit UX] Enable Enter to Submit
**Learning:** In Streamlit, `st.text_input` and `st.button` operate independently by default. Wrapping them in `st.form(..., border=False)` and using `st.form_submit_button` enables the expected "Enter to submit" behavior without introducing unwanted visual changes like additional borders.
**Action:** Use `st.form` for search or input-action groups in Streamlit to improve keyboard accessibility and meet user expectations for form submission.
