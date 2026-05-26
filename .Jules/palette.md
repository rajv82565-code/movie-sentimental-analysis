## 2025-05-22 - [Streamlit Dark Theme and Search Accessibility]
**Learning:** In Streamlit, custom dark themes applied to `body` may be inconsistent; targeting `[data-testid="stAppViewContainer"]` is more robust. Using `st.form(..., border=False)` allows for "Enter to submit" functionality without visual clutter. Semantic headings (`h1`, `h2`) and `role='status'` significantly improve the accessibility tree for screen readers in dynamic data apps.
**Action:** Always use `st.form` for search inputs and target the specific Streamlit app container for theme overrides.
