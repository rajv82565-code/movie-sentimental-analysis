# Palette's Journal - Critical Learnings

## 2025-05-15 - [Streamlit Search UX and Accessibility]
**Learning:** Using `st.form(border=False)` combined with `st.form_submit_button(use_container_width=True)` provides a standard "Enter to submit" search experience and accessible touch targets without introducing unwanted visual boundaries or breaking existing CSS layouts.
**Action:** Always prefer `st.form` for search inputs in Streamlit to meet user expectations for keyboard interactions.

## 2025-05-15 - [Dynamic Result Accessibility]
**Learning:** Streamlit's `st.markdown` with `unsafe_allow_html=True` can be used to inject semantic ARIA roles like `role='status'` and `aria-live='polite'` into result containers, ensuring that dynamic data updates are announced by screen readers.
**Action:** Wrap final results or status indicators in accessible HTML containers to improve the experience for visually impaired users.
