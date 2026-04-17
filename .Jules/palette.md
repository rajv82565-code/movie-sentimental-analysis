## 2025-05-14 - Accessible Dynamic Results in Streamlit
**Learning:** Wrapping dynamic results in a single `st.markdown` call with `role="status"` and `aria-live="polite"` ensures screen readers announce updates immediately. Splitting tags across multiple `st.markdown` calls fails because Streamlit wraps each in an isolated container.
**Action:** Always group related dynamic output into a single HTML block when implementing ARIA live regions in Streamlit.

## 2025-05-14 - Enabling 'Enter to submit' in Streamlit
**Learning:** Using `st.form(border=False)` allows for 'Enter to submit' functionality without changing the visual layout. It also automatically adds an accessibility hint for keyboard users.
**Action:** Use forms for search inputs to improve keyboard accessibility and user intuition.
