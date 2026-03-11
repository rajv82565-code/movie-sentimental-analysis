## 2025-05-14 - [Streamlit Search UX & Accessibility]
**Learning:** Standard text inputs in Streamlit don't support "Enter to submit" by default unless wrapped in an `st.form`. Additionally, custom HTML elements in Streamlit need explicit ARIA roles (`heading`, `status`) to be accessible to screen readers.
**Action:** Always wrap search/input interactions in `st.form(key='...', border=False)` and use semantic HTML roles/attributes in `st.markdown` blocks.
