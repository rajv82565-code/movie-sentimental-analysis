## 2026-05-24 - Streamlit Form for Enter-to-Submit
**Learning:** Wrapping inputs in `st.form` is the primary way to enable standard "Enter to submit" behavior in Streamlit, which significantly improves the keyboard-driven UX.
**Action:** Always use `st.form` for search inputs or data entry fields in Streamlit apps.

## 2026-05-24 - Semantic HTML in Streamlit
**Learning:** Streamlit's default components often use `div` tags for display; manually using `h1` tags within `st.markdown` improves the accessibility tree for screen readers.
**Action:** Use semantic header tags (`h1`-`h6`) for important page sections instead of just styled divs.
