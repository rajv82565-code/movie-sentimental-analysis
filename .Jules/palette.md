## 2026-03-14 - [Semantic Streamlit Accessibility]
**Learning:** Streamlit markdown containers with `aria-live='polite'` may be reported as 'hidden' by Playwright if they lack visible content or dimensions; however, they are critical for notifying screen readers of dynamic content updates in result areas.
**Action:** Always wrap dynamic result headers and status messages in `<div role='status' aria-live='polite'>` using `st.markdown(..., unsafe_allow_html=True)` and ensure user input is escaped using `html.escape()`.
