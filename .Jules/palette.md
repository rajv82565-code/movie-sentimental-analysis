## 2025-05-22 - [Streamlit Dark Theme & Forms]
**Learning:** In Streamlit apps, custom CSS targeting the 'body' tag for background-color is often overridden by the framework's internal styles. Using `[data-testid="stAppViewContainer"]` is more reliable for theme-level styling. Also, wrapping search inputs in `st.form` is essential for enabling "Enter to submit" keyboard accessibility.
**Action:** Use `[data-testid="stAppViewContainer"]` for global background/color overrides and always wrap primary search/input actions in `st.form`.
