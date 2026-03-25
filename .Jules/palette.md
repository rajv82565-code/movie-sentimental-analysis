# Palette's Journal

## 2025-05-15 - Streamlit Form Interaction Pattern
**Learning:** Wrapping `st.text_input` and `st.button` in `st.form` is the primary way to enable 'Enter to submit' in Streamlit. Without this, users are forced to click the button manually, which is a significant keyboard accessibility and UX friction point.
**Action:** Always prefer `st.form` for search or input-heavy components.

## 2025-05-15 - ARIA Labels for Streamlit HTML
**Learning:** When using `st.markdown(..., unsafe_allow_html=True)` to create custom UI components like stat boxes, ARIA roles (status, alert) and `aria-live='polite'` are essential because Streamlit's internal DOM updates can be opaque to screen readers.
**Action:** Use semantic roles in custom HTML within Streamlit apps.
