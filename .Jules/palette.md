## 2026-07-04 - ARIA-live and st.form for Search Accessibility
**Learning:** For screen readers to announce dynamic updates in Streamlit, wrap the results in a single `st.markdown` block with `role="status"`. Additionally, using `st.form` is the standard way to enable "Enter to submit" functionality for text inputs.
**Action:** Use `st.form` for search interfaces and consolidate dynamic result summaries into a single ARIA-live container.
