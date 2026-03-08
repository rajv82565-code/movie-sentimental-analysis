## 2025-05-14 - Accessible Dynamic Content in Streamlit
**Learning:** Streamlit's native components lack built-in ARIA attributes for dynamic updates. Wrapping dynamic results in `st.markdown` with `role='status'` and `aria-live='polite'` ensures that screen readers announce new content immediately. Emojis should also be wrapped in semantic spans with `role='img'` and `aria-label`.
**Action:** Use `st.markdown(f"<div role='status' aria-live='polite'>...</div>", unsafe_allow_html=True)` for any UI element that updates based on user interaction to improve screen reader accessibility.
