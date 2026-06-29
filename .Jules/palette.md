## 2026-06-29 - [Streamlit Search Interaction & A11y]
**Learning:** Streamlit widgets like `st.text_input` do not support "Enter to submit" by default unless wrapped in an `st.form`. For accessibility, dynamic updates must be wrapped in a container with `role="status"` (ARIA-live region) in a single `st.markdown` call to be announced reliably as an atomic update.
**Action:** Always wrap search-like inputs in `st.form` and use single-container ARIA-live regions for results.
