## 2025-05-14 - Streamlit Form and Accessibility
**Learning:** Wrapping Streamlit inputs in an `st.form` enables standard "Enter to submit" behavior, meeting user expectations for search-like interfaces. Adding ARIA roles such as `status`, `group`, and `img` with descriptive labels significantly improves screen reader support for dynamic data visualizations.
**Action:** Always use `st.form` for search/input interactions in Streamlit and include semantic ARIA attributes in custom HTML/Markdown components.
