## 2025-05-14 - [Accessibility and Form UX]
**Learning:** Wrapping Streamlit widgets in `st.form` automatically enables "Enter to submit" and provides accessible hints, but requires using `st.form_submit_button`. Using `role='status'` and `aria-live='polite'` on results containers ensures screen reader users are notified of dynamic updates.
**Action:** Always wrap input/button groups in forms for better keyboard UX and include ARIA live regions for dynamic results.
