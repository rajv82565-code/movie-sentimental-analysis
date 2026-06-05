## 2026-06-05 - [Accessibility] Semantic Headings and Form Interaction
**Learning:** Converting decorative text titles to semantic <h1> tags improves the accessibility tree. In Streamlit, wrapping inputs and buttons in `st.form` (with `border=False` for aesthetics) provides native "Enter to submit" behavior, significantly improving keyboard usability.
**Action:** Always prefer semantic HTML tags over generic divs for headings and use `st.form` for search or input-heavy sections to support standard keyboard interactions.
