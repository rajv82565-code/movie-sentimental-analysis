## 2026-06-19 - Atomic ARIA-live Regions in Streamlit
**Learning:** In Streamlit, each `st.markdown` or widget call is rendered in its own container. ARIA-live status updates (like `role="status"`) only work reliably if the entire status message (header and content) is contained within a single `st.markdown` call. If split across multiple calls, the screen reader may not perceive the relationship or announce the update atomically.
**Action:** Always wrap dynamic results that need screen reader announcement in a single `st.markdown` block with `role="status"`.

## 2026-06-19 - Form Submission Micro-UX
**Learning:** Users instinctively expect "Enter" to submit search forms. Streamlit's `st.text_input` doesn't support this by default for custom button actions. Wrapping the input and button in `st.form(key='...', border=False)` enables this native behavior while allowing custom CSS to maintain a "card" or "container" aesthetic via the `[data-testid="stForm"]` selector.
**Action:** Use `st.form` for search interfaces to improve keyboard accessibility and user intuition.
