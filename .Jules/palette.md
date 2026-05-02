## 2026-05-02 - [Streamlit Search Robustness & Feedback]
**Learning:** In Streamlit applications using pandas for data filtering, disabling regex in `str.contains` is critical to prevent app crashes from user input containing special characters like `(`. Additionally, providing specific examples from the dataset in a "no results" state significantly improves discoverability in data-driven apps.
**Action:** Always use `regex=False` for simple substring searches and implement helpful empty states with actionable examples.
