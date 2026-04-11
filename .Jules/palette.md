## 2025-05-14 - [Security] XSS Vulnerability when using raw HTML in Streamlit
**Learning:** Using `st.markdown` with `unsafe_allow_html=True` to inject semantic attributes (like `role="status"`) can introduce XSS vulnerabilities if user-provided strings are interpolated without sanitization. Streamlit does not automatically escape content inside raw HTML blocks.
**Action:** Always use `html.escape()` on user-controlled variables before including them in `st.markdown` calls that use `unsafe_allow_html=True`.

## 2025-05-14 - [Accessibility] Screen Reader Notifications for Dynamic Results
**Learning:** In Streamlit, results that appear dynamically after a long-running process (like NLP analysis) are often missed by screen reader users unless an ARIA live region is used.
**Action:** Wrap the results summary header in a tag with `role="status"` and `aria-live="polite"` to ensure the update is announced.

## 2025-05-14 - [UX] Improving Discoverability with Suggestions
**Learning:** For dataset-driven search tools, a generic "No results" message is a dead end. Providing concrete examples of valid search terms from the dataset drastically reduces user bounce rate.
**Action:** Use `st.info` to provide a bulleted list of valid example inputs when a search returns zero results.
