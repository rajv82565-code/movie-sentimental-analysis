## 2026-07-05 - Streamlit Form and ARIA-live Integration
**Learning:** In Streamlit, using `st.form` enables native 'Enter to submit' behavior, which is a significant micro-UX win for search interfaces. Additionally, wrapping dynamic results in a single `st.markdown` block with `role="status"` is essential for atomic announcements in screen readers.
**Action:** Always use `st.form` for search inputs and ensure result summaries are contained within a single ARIA-live region for better accessibility.
