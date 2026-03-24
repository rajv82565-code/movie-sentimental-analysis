## 2025-05-15 - Improving Streamlit Search Experience
**Learning:** Using `st.form` in Streamlit is the most effective way to enable "Enter to submit" functionality, which significantly improves keyboard UX. Additionally, providing specific search examples in an `st.info` block when no results are found prevents user frustration in dataset-driven apps.
**Action:** Always wrap search inputs in `st.form` and provide discoverability aids like placeholders and empty-state suggestions.

## 2025-05-15 - Emoji Accessibility in Streamlit
**Learning:** Visual sentiment indicators (emojis) are often skipped by screen readers unless explicitly marked. Wrapping them in a `span` with `role='img'` and `aria-label` ensures that the sentiment is communicated to all users.
**Action:** Use semantic HTML for emojis that convey meaningful state or feedback.
