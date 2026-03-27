## 2025-03-27 - Streamlit UX and Accessibility Improvements
**Learning:** In Streamlit, wrapping inputs in `st.form(..., border=False)` is a non-invasive way to enable "Enter to submit" functionality, which significantly improves the UX for search-based interfaces. Adding `st.info` with concrete examples when a search fails transforms a dead-end into a helpful discovery path.
**Action:** Use `st.form` for all search inputs. Always provide search suggestions in empty states for dataset-driven apps. Wrap emojis in `<span role="img" aria-label="...">` when using `st.markdown` for results.
