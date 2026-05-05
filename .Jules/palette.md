## 2026-05-05 - [Streamlit Form Accessibility]
**Learning:** In Streamlit, using `st.text_input` and `st.button` separately does not support "Enter to submit" by default. Wrapping them in `st.form(..., border=False)` provides this functionality without changing the visual layout significantly.
**Action:** Always wrap search or input groups in `st.form` to ensure keyboard accessibility.
