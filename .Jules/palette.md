## 2025-05-14 - [Streamlit UX/Accessibility Patterns]
**Learning:** Wrapping Streamlit input and button in `st.form(key="...", border=False)` with an `st.form_submit_button` is the best way to enable standard "Enter to submit" behavior while maintaining a clean UI. Adding `role="status"` and `aria-live="polite"` to dynamic result `div`s (e.g. `st.markdown(..., unsafe_allow_html=True)`) ensures screen readers announce results as they update.
**Action:** Always use `st.form` for search-like inputs and wrap result containers in ARIA live regions for better accessibility.
