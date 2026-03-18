## 2026-03-18 - Streamlit Keyboard Accessibility and Form Submission
**Learning:** Wrapping input widgets in `st.form` is the standard way to enable 'Enter to submit' functionality in Streamlit, which significantly improves keyboard accessibility and overall UX.
**Action:** Always prefer `st.form` for search inputs or any data entry that requires a submit action.

## 2026-03-18 - Screen Reader Accessibility in Streamlit
**Learning:** Using `role="status"` and `aria-live="polite"` in raw HTML within `st.markdown` allows for screen reader announcements of dynamic content changes in Streamlit.
**Action:** Wrap critical analysis results or status updates in semantic HTML with these ARIA attributes to ensure accessibility for visually impaired users.

## 2026-03-18 - Sanitizing User Input in Streamlit HTML
**Learning:** When using `st.markdown` with `unsafe_allow_html=True` to include ARIA attributes or custom styles, user-provided content must be sanitized to prevent XSS.
**Action:** Use `html.escape()` on any variable derived from user input before embedding it in an HTML string passed to `st.markdown`.
