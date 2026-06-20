## 2025-06-20 - Streamlit Accessibility and UX Patterns

**Learning:** In Streamlit apps, custom CSS targeting the 'body' tag for background-color is often overridden; using the '[data-testid="stAppViewContainer"]' selector ensures persistent, theme-level styling. Additionally, ARIA-live regions (role='status') must be contained within a single st.markdown call to be effectively announced by screen readers, as Streamlit renders separate widget calls in distinct DOM containers.

**Action:** Use specific data-testid selectors for theme-level CSS and group live status updates within a single st.markdown block to ensure atomic screen reader announcements.
