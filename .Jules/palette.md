## 2026-04-20 - Fixing Unreadable Text in Streamlit Alert Components with Custom Dark Themes
**Learning:** When applying a custom dark background to a Streamlit app using `[data-testid="stAppViewContainer"]`, default alert components like `st.info` or `st.warning` may still use dark text, making them unreadable. Standard CSS overrides like `st.markdown` with inline styles often fail because Streamlit wraps components in nested divs that reset styles.
**Action:** Use high-specificity CSS targeting `[data-testid="stNotification"] *` to force the text color (e.g., `#f1f5f9 !important`) and manually set a compatible `background-color` for the notification container to ensure contrast.

## 2026-04-20 - Enabling 'Enter to Submit' in Streamlit with st.form
**Learning:** Standard `st.text_input` and `st.button` combinations in Streamlit require a manual click and do not support the 'Enter' key for submission by default. This is a common accessibility and UX friction point.
**Action:** Wrap the input and button widgets in `st.form(key='...', border=False)` and use `st.form_submit_button`. This automatically enables 'Enter to submit' and adds an assistive 'Press Enter to submit form' hint for screen readers.
