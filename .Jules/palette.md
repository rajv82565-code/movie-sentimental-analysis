## 2026-06-21 - Streamlit Layout and Accessibility
**Learning:** Manual HTML `<div>` wrappers in Streamlit are unreliable because each `st.markdown` call is rendered in its own container, causing unclosed tags to be auto-closed by the browser and breaking layout logic (e.g., 'card' wrappers). Additionally, mixing Markdown (e.g., `###`) inside HTML strings often fails to render correctly.
**Action:** Use native Streamlit containers like `st.form` for grouping and target them via `data-testid` selectors in CSS for styling. Use pure semantic HTML (e.g., `<h3>`) inside `st.markdown` when custom wrappers (like ARIA-live regions) are required.

## 2026-06-21 - Search UX and ARIA-live
**Learning:** Screen readers do not automatically announce dynamic updates in Streamlit. Implementing a single `st.markdown` block with `role='status'` that contains both the results header and summary ensures atomic and accessible announcements.
**Action:** Wrap result summaries in a `div[role='status']` and sanitize user-provided search terms with `html.escape()` before rendering.
