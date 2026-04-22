## 2025-05-14 - Accessible Live Regions in Streamlit
**Learning:** To make dynamic content screen-reader accessible in Streamlit, wrap the output text in a complete HTML element (e.g., `<div role="status" aria-live="polite">...</div>`) within a single `st.markdown` call. Splitting opening and closing tags across multiple `st.markdown` calls creates broken HTML because Streamlit wraps each call in an isolated container. If multi-column layouts are needed within this region, use raw HTML with flexbox styling instead of `st.columns`.
**Action:** Use a single `st.markdown` with raw HTML and flexbox for accessible, multi-column dynamic results.

## 2025-05-14 - Streamlit Form for 'Enter to Submit'
**Learning:** Wrapping widgets in `st.form` automatically enables 'Enter to submit' functionality and adds an accessibility hint. Using `border=False` preserves the UI design while providing these micro-UX benefits.
**Action:** Always wrap input-button groups in `st.form(..., border=False)` for better keyboard accessibility.
