## 2025-05-14 - Streamlit Dark Theme & Form UX

**Learning:** Streamlit apps require specific CSS selectors like `[data-testid="stAppViewContainer"]` to reliably override the global background and text colors in a custom dark theme. Additionally, wrapping widgets in `st.form(..., border=False)` is an effective way to enable 'Enter to submit' functionality without altering the visual layout.

**Action:** Use `[data-testid="stAppViewContainer"]` for theme overrides and `st.form` for better keyboard accessibility in Streamlit projects.

## 2025-05-14 - Streamlit HTML and ARIA Live Regions

**Learning:** Streamlit's block-based rendering means you cannot wrap multiple native Streamlit components in a single custom HTML `div` by splitting tags across multiple `st.markdown` calls. Each call is isolated.

**Action:** Apply `role='status'` and `aria-live='polite'` directly to the specific `st.markdown` elements that display dynamic results, rather than trying to wrap an entire section of components.
