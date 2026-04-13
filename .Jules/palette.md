## 2025-05-14 - Correct Streamlit aria-live implementation
**Learning:** In Streamlit, splitting HTML tags (like `div` or `span`) across multiple `st.markdown` calls results in broken HTML because each call is rendered as an independent React component. This makes `aria-live` containers ineffective if they are split.
**Action:** Always wrap the entire content intended for a screen-reader announcement within a single `st.markdown` call using a complete HTML element (e.g., `<div role="status" aria-live="polite">...</div>`).
