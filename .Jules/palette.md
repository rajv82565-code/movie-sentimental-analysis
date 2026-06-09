## 2026-06-09 - XSS Prevention in Streamlit
**Learning:** Using `unsafe_allow_html=True` in `st.markdown` to render custom HTML components requires explicit sanitization of any user-provided strings within that HTML to prevent XSS vulnerabilities.
**Action:** Always use `html.escape()` on user-controlled input before interpolating it into HTML strings passed to `st.markdown(..., unsafe_allow_html=True)`.

## 2026-06-09 - Streamlit Containerization and CSS
**Learning:** Manually opening HTML tags like `<div>` in one `st.markdown` call and closing them in another can cause layout glitches (like empty styled boxes) because Streamlit renders each call in its own isolated container.
**Action:** Avoid spanning HTML wrappers across multiple `st.markdown` calls; instead, use native Streamlit containers or encapsulate the entire HTML block in a single `st.markdown` call.
