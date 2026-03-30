## 2025-05-14 - Streamlit Accessibility and 'Enter to submit'
**Learning:** Using `st.form` is the standard way to enable 'Enter to submit' in Streamlit, which significantly improves the UX for search-heavy applications. Adding `aria-live='polite'` to results containers ensures that screen reader users are notified when the sentiment analysis completes and the DOM updates.
**Action:** Always wrap search inputs in `st.form` and use `aria-live` for dynamic result areas in Streamlit apps.
