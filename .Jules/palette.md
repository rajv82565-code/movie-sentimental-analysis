## 2025-05-22 - Improved Streamlit Search with st.form
**Learning:** Using `st.form(..., border=False)` in Streamlit is an excellent way to enable "Enter to submit" functionality for search inputs without adding unwanted visual clutter, significantly improving keyboard accessibility and user intuition.
**Action:** Always prefer wrapping search inputs and their corresponding action buttons in an `st.form` to ensure standard web behavior is maintained in Streamlit apps.

## 2025-05-22 - Semantic HTML in Streamlit
**Learning:** Converting decorative `div` titles to semantic `<h1>` and `<h2>` tags improves the accessibility tree for screen readers while maintaining visual design through CSS classes.
**Action:** Audit Streamlit apps for purely decorative headers and replace them with semantic heading tags to enhance accessibility.
