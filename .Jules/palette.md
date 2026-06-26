## 2026-06-26 - [Streamlit Search UX & Accessibility]
**Learning:** Using `st.form` in Streamlit natively supports "Enter to submit" and provides a stable container for custom styling via `[data-testid="stForm"]`, avoiding layout glitches common with manual HTML `<div>` wrappers. Adding `role='status'` to result headers ensures dynamic updates are accessible to screen readers.
**Action:** Always wrap search inputs in `st.form`, use `regex=False` for robust `str.contains` filtering, and sanitize user-provided display strings with `html.escape()` when rendering in Markdown.
