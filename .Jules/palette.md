## 2025-05-15 - [Streamlit Search UX & Robustness]
**Learning:** In Streamlit, wrapping search inputs in 'st.form(..., border=False)' enables the expected "Enter to submit" behavior without adding redundant visual borders to existing card layouts. Additionally, always use 'regex=False' in pandas 'str.contains' for user-provided search strings to prevent application crashes caused by special regex characters (e.g., parentheses in movie titles).
**Action:** Use 'st.form' with 'border=False' for all search interfaces and ensure substring matching disables regex by default.
