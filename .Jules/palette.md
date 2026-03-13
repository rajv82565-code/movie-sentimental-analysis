## 2025-05-22 - [Streamlit Search Accessibility]
**Learning:** Using `st.form` in Streamlit not only enables 'Enter to submit' but also provides a clear keyboard interaction hint for users. Dynamic results rendered via raw HTML in `st.markdown` require manual `role='status'` and `aria-live='polite'` attributes to be detectable by screen readers.
**Action:** Always wrap search inputs in `st.form` for better keyboard UX and ensure custom HTML result containers have proper ARIA live region attributes.
