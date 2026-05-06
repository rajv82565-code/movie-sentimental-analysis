## 2026-05-06 - [Streamlit Search Input Robustness]
**Learning:** Using `pandas.Series.str.contains()` on user-provided strings in Streamlit can crash the application if the user enters special regex characters (like `(` or `[`).
**Action:** Always set `regex=False` when performing simple substring searches based on user input to ensure application stability.

## 2026-05-06 - [Enabling 'Enter to Submit' in Streamlit]
**Learning:** Streamlit `st.text_input` doesn't support 'Enter to submit' by default unless wrapped in an `st.form`.
**Action:** Wrap search or input-heavy components in `st.form(..., border=False)` and use `st.form_submit_button` to provide standard keyboard interactions without changing the visual layout.
