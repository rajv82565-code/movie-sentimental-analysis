## 2025-05-14 - Streamlit Accessibility and Interaction Patterns
**Learning:** To enable "Enter to submit" in Streamlit, use `st.form(key='...', border=False)`. For accessibility, wrap results in a single `st.markdown` block with `role='status'` and `aria-live='polite'`. This ensures screen readers announce the entire update as a single event. When using `unsafe_allow_html=True` for these attributes, always sanitize user-provided strings with `html.escape()`.
**Action:** Use `st.form` for search inputs and contiguous HTML blocks for ARIA live regions in future Streamlit tasks.
