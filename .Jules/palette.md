## 2025-05-15 - Streamlit Accessibility Live Regions
**Learning:** To make dynamic content screen-reader accessible in Streamlit, wrap the output text in a complete HTML element (e.g., `<div role="status" aria-live="polite">...</div>`) within a single `st.markdown` call. Splitting opening and closing tags across multiple `st.markdown` calls creates broken HTML because Streamlit wraps each call in an isolated container.
**Action:** Always combine interactive results and their ARIA wrappers into a single `st.markdown(..., unsafe_allow_html=True)` call.

## 2025-05-15 - Streamlit Form for 'Enter to submit'
**Learning:** Using `st.form(..., border=False)` is an excellent way to enable 'Enter to submit' functionality for search inputs without changing the visual layout of the application.
**Action:** Use `st.form` to wrap search inputs and action buttons in Streamlit apps to improve keyboard accessibility.

## 2025-05-15 - Robust Search Input
**Learning:** Using `pandas.Series.str.contains` with `regex=True` (default) can cause app crashes if users input special regex characters like `(` or `+`.
**Action:** Always set `regex=False` when performing simple substring searches in pandas to ensure application stability.
