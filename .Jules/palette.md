## 2025-05-14 - Streamlit Accessibility and Form Interaction
**Learning:** Wrapping Streamlit inputs in `st.form` enables the expected "Enter to submit" behavior, which is a significant UX win for search interfaces. Additionally, using `aria-live="polite"` within `st.markdown` (with `unsafe_allow_html=True`) allows screen readers to announce dynamic content updates without requiring a page reload.
**Action:** Always wrap search-like inputs in `st.form(border=False)` and include `aria-live` regions for status updates in Streamlit apps.

## 2025-05-14 - Security in Streamlit Markdown
**Learning:** Using `st.markdown` with `unsafe_allow_html=True` to include ARIA roles or custom HTML structure introduces XSS vulnerabilities if user-provided strings are included.
**Action:** Always wrap user-provided variables in `html.escape()` when injecting them into `st.markdown` blocks that use `unsafe_allow_html=True`.
