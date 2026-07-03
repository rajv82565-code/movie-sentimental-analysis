## 2025-05-15 - Streamlit Form for Micro-UX
**Learning:** Wrapping search inputs in `st.form` is essential in Streamlit to enable "Enter to submit" functionality, which users expect. However, replacing manual HTML `div` wrappers with `st.form` requires targeting `[data-testid="stForm"]` in CSS to maintain consistent "card" styling while avoiding the default border.
**Action:** Use `st.form` for all search/input clusters and apply custom card styles to the form container itself.
