## 2026-04-18 - Improving discoverability in dataset-driven search
**Learning:** In applications where search is performed against a fixed dataset, providing a list of valid examples when a search returns no results significantly reduces user frustration and improves discoverability.
**Action:** Always include an empty-state "suggestions" block with representative examples from the underlying dataset.

## 2026-04-18 - Enabling keyboard accessibility in Streamlit
**Learning:** Streamlit widgets like `st.text_input` do not support "Enter to submit" by default unless wrapped in `st.form`. This is a critical accessibility and micro-UX win for keyboard users.
**Action:** Wrap search or input groups in `st.form(..., border=False)` to enable standard form submission behavior without altering the visual layout.
