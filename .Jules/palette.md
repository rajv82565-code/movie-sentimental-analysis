## 2026-05-12 - Accessible Live Regions in Streamlit
**Learning:** Streamlit's native layout components (like `st.columns`) render in separate DOM containers, which breaks ARIA live region continuity if a screen reader expects a single update.
**Action:** Use raw HTML with Flexbox inside a single `st.markdown(..., unsafe_allow_html=True)` call to ensure the entire results area is a single contiguous DOM element with `role='status'` and `aria-live='polite'`.

## 2026-05-12 - Enabling "Enter to Submit" in Streamlit
**Learning:** Streamlit `st.text_input` does not trigger a sibling `st.button` on Enter by default.
**Action:** Wrap the input and button in `st.form(..., border=False)` and use `st.form_submit_button` to provide a standard, accessible form experience without changing the visual layout.
