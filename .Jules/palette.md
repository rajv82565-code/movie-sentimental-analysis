## 2026-05-21 - [Streamlit Keyboard Accessibility]
**Learning:** Standard Streamlit `st.text_input` and `st.button` combinations do not support "Enter to submit" by default, which violates user expectations for search interfaces.
**Action:** Always wrap search or input-heavy components in `st.form(..., border=False)` to enable keyboard submission without altering the visual design.
