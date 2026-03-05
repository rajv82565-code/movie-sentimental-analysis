## 2025-05-14 - Streamlit UX & Accessibility Patterns

**Learning:** Streamlit's `st.text_input` does not trigger a re-run on "Enter" unless it is the only widget or wrapped in an `st.form`. Wrapping search inputs in `st.form(border=False)` provides a native "Enter to submit" experience without altering the layout. Additionally, CSS background overrides in Streamlit are most reliable when targeting `[data-testid="stAppViewContainer"]` with `!important`.

**Action:** Always wrap search-like inputs in `st.form` to meet user keyboard expectations, and use specific Streamlit data-testid selectors for reliable theme styling. Use `role="status"` and labeled emojis for accessible dynamic updates.
