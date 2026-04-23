## 2025-05-14 - Accessible Dynamic Content in Streamlit
**Learning:** To make dynamic content screen-reader accessible in Streamlit, wrap the output in a single HTML element with `role="status"` and `aria-live="polite"`. Avoid splitting tags across multiple `st.markdown` calls as Streamlit's container-based rendering breaks the HTML structure.
**Action:** Use a single `st.markdown` call with raw HTML and CSS (like Flexbox) for dynamic results regions instead of native layout components like `st.columns` if those results need to be part of a continuous ARIA live region.

## 2025-05-14 - Streamlit Form for 'Enter to Submit'
**Learning:** Using `st.form` is the standard way to enable 'Enter to submit' in Streamlit, which improves keyboard accessibility and user intuition. Replacing `st.button` with `st.form_submit_button` is required.
**Action:** Always prefer `st.form` for search inputs or any single-input actions to provide a smoother UX.
