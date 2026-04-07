## 2025-05-15 - Streamlit Accessibility and Interaction Patterns
**Learning:** Standard Streamlit widgets like `st.text_input` do not support "Enter to submit" by default unless wrapped in an `st.form`. Additionally, dynamic content rendered via `st.markdown` is not automatically announced by screen readers.
**Action:** Always wrap search/input groups in `st.form(..., border=False)` for a seamless "Enter to submit" experience without visual regressions. Manually inject `role="status"` and `aria-live="polite"` into result containers to ensure accessibility for dynamic updates.
