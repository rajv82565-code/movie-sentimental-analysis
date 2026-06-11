## 2026-06-11 - [Streamlit Form UX & Accessibility]
**Learning:** Using `st.form(..., border=False)` allows enabling "Enter to submit" functionality while maintaining full control over the container's visual styling via the `[data-testid="stForm"]` CSS selector. Additionally, ARIA-live regions in Streamlit must be contained within a single `st.markdown` call to ensure the browser perceives the status update correctly.
**Action:** Always prefer `st.form` for search inputs to improve keyboard accessibility, and ensure status updates are wrapped in a single markdown block with `role="status"`.
