## 2025-05-15 - Streamlit Search UX & Accessibility
**Learning:** Standard Streamlit buttons don't support 'Enter to submit' by default. Wrapping input widgets in `st.form(..., border=False)` enables this native browser behavior and automatically adds an accessibility hint. Additionally, when using `st.markdown` with `unsafe_allow_html=True` to create custom ARIA-live regions, explicit sanitization with `html.escape()` is critical to prevent XSS.

**Action:** Always use `st.form` for search interfaces to improve keyboard accessibility. Sanitize all user-provided strings when interpolating into raw HTML blocks. Use `[data-testid="stAppViewContainer"]` and `[data-testid="stHeader"]` in custom CSS to reliably theme the entire Streamlit viewport.
