## 2025-05-21 - Robust Streamlit Search Input
**Learning:** Using `pandas.Series.str.contains` with user-provided strings can cause app crashes if the string contains special regex characters like `(` or `*`.
**Action:** Always use `regex=False` when performing substring searches on user input to ensure the app remains stable regardless of input content.

## 2025-05-21 - Accessible Streamlit Live Regions
**Learning:** Streamlit's reactive nature can be confusing for screen reader users if results appear without announcement. Standard `st.write` calls do not automatically trigger live region updates.
**Action:** Wrap search results in a custom HTML `div` with `role="status"` via `st.markdown(..., unsafe_allow_html=True)` to ensure assistive technologies announce content updates immediately.

## 2025-05-21 - Global Streamlit Theming
**Learning:** Styling the `body` tag in Streamlit CSS blocks often fails to override the default app background or text color due to Streamlit's internal layout structure and CSS priority.
**Action:** Target `[data-testid="stAppViewContainer"]` in custom CSS to reliably override global background and text colors for consistent theme application.
