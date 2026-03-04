## 2025-03-04 - Streamlit Accessibility and Form Interaction
**Learning:** Using `st.form` in Streamlit is essential for 'Enter to submit' UX, but requires a unique `key`. To make dynamic results accessible to screen readers, wrapping them in a `div` with `role='status'` and `aria-live='polite'` via `st.markdown(..., unsafe_allow_html=True)` is an effective pattern.
**Action:** Always wrap search inputs in `st.form` for standard keyboard behavior and use `aria-live` containers for dynamic result areas.
