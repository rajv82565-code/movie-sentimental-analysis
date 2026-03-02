## 2025-05-14 - [Streamlit Search UX & Accessibility]
**Learning:** Using `st.form` with `border=False` enables the expected "Enter to submit" behavior for search inputs in Streamlit without introducing unwanted visual boxes. Combining this with `aria-live="polite"` for result areas and `html.escape()` for user input in Markdown ensures a search experience that is both accessible for screen readers and secure against XSS.
**Action:** Always wrap search-like inputs in an `st.form` and use `aria-live` regions for dynamic result updates.
