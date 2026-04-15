## 2025-05-15 - [Safe String Matching in Streamlit/Pandas]
**Learning:** Using `pandas.Series.str.contains` with user-provided input can cause application crashes if the input contains special regex characters (like `(` or `[`).
**Action:** Always use `regex=False` when performing simple substring searches based on user input to ensure application stability.

## 2025-05-15 - [Accessible Dynamic Content in Streamlit]
**Learning:** Streamlit wraps each `st.markdown` call in its own container, which can break semantic HTML if tags are split across calls.
**Action:** Wrap the entire dynamic result block in a single `st.markdown` call with `role="status"` and `aria-live="polite"` to ensure screen readers correctly announce updates.
