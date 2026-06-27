## 2026-06-27 - [XSS Protection in ARIA-live Regions]
**Learning:** Using `st.markdown(..., unsafe_allow_html=True)` to implement ARIA-live regions with user-provided strings (like search terms) creates an XSS vulnerability if the strings are not escaped.
**Action:** Always use `html.escape()` for user-provided strings when interpolating them into HTML blocks in Streamlit to ensure security while maintaining accessibility.

## 2026-06-27 - [Maintaining Visual Consistency with st.form]
**Learning:** In Streamlit, wrapping inputs in `st.form` enables "Enter to submit" but can lead to visual regressions if results are rendered outside the form while the styling is applied to the form container.
**Action:** Ensure that all related UI elements, including search results, are rendered within the same styled container (like `st.form`) to maintain visual consistency and grouped interaction patterns.
