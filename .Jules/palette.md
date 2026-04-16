## 2025-05-15 - Improving Streamlit Interactivity and Accessibility

**Learning:** Streamlit's `st.text_input` does not support "Enter to submit" by default when paired with a standard `st.button`. Wrapping them in `st.form(key=..., border=False)` enables this standard UX behavior without affecting the visual layout. Additionally, dynamic content updates in Streamlit are often missed by screen readers; using `st.markdown` with `role="status"` and `aria-live="polite"` ensures these updates are announced.

**Action:** Always wrap input/button pairs in a borderless `st.form` to support keyboard users and use ARIA live regions for dynamic results.
