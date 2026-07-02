## 2026-07-02 - Streamlit Form Button Styling & Regex Search
**Learning:** Streamlit's `st.form_submit_button` does not inherit CSS styles targeting `.stButton > button`, causing visual regressions if custom button themes are used. Additionally, using `str.contains()` for search without `regex=False` can crash the UI if users input special characters like `(` or `[`.
**Action:** Always include `[data-testid="stFormSubmitButton"] > button` in custom CSS button selectors and set `regex=False` in pandas string searches to ensure robustness against user input.
