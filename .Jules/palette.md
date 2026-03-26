## 2025-05-15 - Streamlit Form and Accessibility
**Learning:** Wrapping Streamlit input and button widgets in an st.form with border=False is an effective way to enable "Enter to submit" functionality without altering the existing layout. Additionally, when using emojis as meaningful UI indicators, they should be wrapped in HTML with role="img" and an aria-label for screen reader accessibility.

**Action:** Always prefer st.form for search/input groups to provide standard keyboard behavior and use accessible HTML for visual indicators like emojis.
