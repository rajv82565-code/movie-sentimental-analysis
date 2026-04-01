## 2025-05-14 - Streamlit Accessibility and Form UX
**Learning:** Using `st.form` with `border=False` is a clean way to enable 'Enter to submit' functionality in Streamlit without altering the visual layout. For screen reader accessibility, wrapping dynamic results in a `div` with `role="status"` and `aria-live="polite"` within `st.markdown` ensures that users are notified when the state updates after a long-running search.
**Action:** Always wrap search-like inputs in `st.form` and use semantic ARIA roles for dynamic content blocks in Streamlit apps.
