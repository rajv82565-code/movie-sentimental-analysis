## 2025-05-15 - Improving Streamlit Search Interaction and Accessibility

**Learning:** In Streamlit, wrapping inputs in `st.form` is essential for supporting "Enter to submit" behavior, which users expect in search interfaces. Additionally, applying custom styling to `[data-testid="stForm"]` allows for maintaining a "card" aesthetic without relying on manual HTML `<div>` wrappers that can cause layout glitches in Streamlit's containerized rendering.

**Action:** Always use `st.form` for search inputs and target its data-testid for custom card styles.

## 2025-05-15 - Robust String Filtering in Pandas

**Learning:** When using `df.str.contains()` with user-provided search terms, setting `regex=False` is a critical UX and security measure. It prevents the application from crashing when users enter special characters (e.g., `(`, `*`, `[`) that are invalid or computationally expensive regular expressions.

**Action:** Default to `regex=False` for all user-facing string search functionality in pandas.

## 2025-05-15 - Atomic ARIA-live regions in Streamlit

**Learning:** For screen readers to correctly announce dynamic updates in Streamlit, the ARIA-live container (`role="status"`) must be updated atomically. This means the heading and the result summary should be contained within a single `st.markdown` call. If they are split across multiple calls, screen readers may miss parts of the update because Streamlit renders each call in a separate DOM container.

**Action:** Consolidate status updates into a single `st.markdown` block with `role="status"`.
