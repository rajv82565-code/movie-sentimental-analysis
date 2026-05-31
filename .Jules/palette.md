## 2026-05-31 - Card Layout with Form Submission
**Learning:** In Streamlit, using `st.form(..., border=False)` allows for "Enter to submit" functionality while the `[data-testid="stForm"]` selector can be used in custom CSS to implement a "card" visual pattern (background, padding, border-radius) without interfering with default widget borders.
**Action:** Use `st.form` to wrap search or input groups to improve keyboard accessibility, and target its test ID for consistent container styling.
