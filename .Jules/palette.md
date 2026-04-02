## 2025-05-14 - [Streamlit UX and Security]
**Learning:** Using `st.form` in Streamlit automatically enables 'Enter to submit' and adds an accessibility hint. However, when using `st.markdown` with `unsafe_allow_html=True` for ARIA live regions, user-provided text must be handled carefully to avoid XSS.
**Action:** Always use Streamlit's native components (like `st.subheader`) for user-provided text even inside custom ARIA containers, or ensure the container is opened and closed around safe native calls.
