## 2025-05-15 - [Streamlit Search UX and Accessibility]
**Learning:** Streamlit `st.text_input` doesn't support "Enter to submit" by default unless wrapped in `st.form`. Additionally, decorative titles in `st.markdown` should be converted to semantic `<h1>` tags to improve the accessibility tree.
**Action:** Always wrap search inputs in `st.form` with `border=False` for a seamless UX, and use semantic heading tags instead of styled `<div>` for titles.
