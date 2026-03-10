## 2025-05-15 - Streamlit Form Wrapper for Search UX
**Learning:** Wrapping search inputs in `st.form` (with `border=False` for minimal impact) is the most efficient way to enable "Enter to submit" functionality in Streamlit, aligning with standard user expectations for search fields.
**Action:** Always prefer `st.form` wrappers for interactive search or data entry modules in Streamlit to improve keyboard accessibility and user flow.

## 2025-05-15 - ARIA Labels for Dynamic Content in Streamlit
**Learning:** Dynamic results in Streamlit (like sentiment labels) are not automatically announced by screen readers when they appear. Wrapping them in a `<div role="status" aria-live="polite">` using `st.markdown(..., unsafe_allow_html=True)` ensures accessible updates.
**Action:** Use explicit ARIA status roles for any results or feedback that appears as a result of a button click or form submission.
