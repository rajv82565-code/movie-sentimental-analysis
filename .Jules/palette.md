## 2026-07-01 - [Streamlit Search UX & Accessibility]
**Learning:** Wrapping search inputs in 'st.form' with 'border=False' enables 'Enter to submit' functionality without breaking custom 'card' layouts. Additionally, using 'regex=False' in pandas string searches prevents crashes from special characters in user input, and 'html.escape()' is vital for security when rendering user strings in HTML blocks.
**Action:** Always use 'st.form' for search interfaces in Streamlit to meet standard keyboard expectations, and sanitize user-provided strings before interpolation in HTML.
