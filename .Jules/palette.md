## 2025-05-14 - Streamlit Enter-to-Submit and Suggestions
**Learning:** Streamlit apps often lack "Enter to submit" functionality by default because each widget update triggers a rerun. Wrapping inputs in `st.form(..., border=False)` with a `st.form_submit_button` enables this expected behavior while maintaining UI consistency. Additionally, providing search suggestions in an `st.info` block for empty result states prevents "dead ends" and improves discoverability.
**Action:** Use `st.form` for search interfaces in Streamlit and always provide example inputs when a user's search returns no results.

## 2025-05-14 - Streamlit Accessibility with ARIA Roles
**Learning:** Screen readers may not automatically announce dynamic content changes in Streamlit. Adding `role="status"` and `aria-live="polite"` to HTML elements within `st.markdown(..., unsafe_allow_html=True)` ensures that results are announced when they appear.
**Action:** Wrap key result summaries in accessible HTML containers when using Streamlit for data-driven outputs.
