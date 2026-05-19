## 2025-05-15 - [Streamlit Search UX & Accessibility]
**Learning:** In Streamlit, using `st.form` is essential for standard web "Enter to submit" behavior, which users expect in search interfaces. Additionally, custom CSS targeting `[data-testid="stAppViewContainer"]` is more reliable than `body` for applying global background themes, and `[data-testid="stHeader"]` should be made transparent to integrate with dark themes.
**Action:** Always wrap search inputs in `st.form(border=False)` and use specific data-testid selectors for theme overrides in Streamlit apps.
