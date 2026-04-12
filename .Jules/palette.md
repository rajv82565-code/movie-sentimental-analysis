## 2025-05-14 - Streamlit 'Enter to submit' UX
**Learning:** In Streamlit, users often expect to submit text inputs by pressing Enter. Using `st.form` with `border=False` enables this behavior without adding visual clutter, significantly improving the interaction flow.
**Action:** Wrap search inputs and their corresponding action buttons in an `st.form` whenever a single primary action is intended.
