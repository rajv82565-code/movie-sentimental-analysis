## 2026-06-24 - Streamlit Form and ARIA-live Integration
**Learning:** Wrapping Streamlit input widgets in `st.form` is essential for supporting 'Enter to submit' behavior, which users expect from search interfaces. Additionally, ARIA-live regions in Streamlit must be contained within a single `st.markdown` call to be correctly perceived by screen readers as atomic updates.
**Action:** Always use `st.form` for search/input groups and wrap dynamic result headers in `div role="status"` within a single markdown block.
