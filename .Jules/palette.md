## 2025-04-30 - Improving 'Enter to submit' and empty states in Streamlit

**Learning:** Using `st.form(border=False)` allows for a seamless 'Enter to submit' experience without altering the visual layout with extra borders. Additionally, providing explicit data examples in empty states (e.g., via `st.info`) significantly improves discoverability in dataset-driven apps.

**Action:** Always wrap search inputs and buttons in `st.form` for accessibility and provide concrete examples when a user query returns no results.
