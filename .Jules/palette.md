## 2025-05-22 - Streamlit Custom Theme Persistence
**Learning:** In Streamlit apps, custom CSS targeting the 'body' tag for background-color is often overridden by the framework's internal styles; use the '[data-testid="stAppViewContainer"]' selector for persistent, theme-level background and text color styling.
**Action:** Always target `[data-testid="stAppViewContainer"]` for global app styling and `[data-testid="stHeader"]` for header transparency in Streamlit custom themes.
