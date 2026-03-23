## 2026-03-23 - [Streamlit UX: Enter to Submit & Helpful Empty States]
**Learning:** In Streamlit, native `st.text_input` and `st.button` components are disconnected, preventing 'Enter' key submission. Wrapping them in `st.form(..., border=False)` and using `st.form_submit_button` enables this expected behavior without altering the visual layout. Additionally, when a user search fails (empty result set), providing a specific list of valid examples (e.g., movie titles in the dataset) via `st.info` significantly improves discoverability and reduces user frustration.
**Action:** Always prefer `st.form` for search interfaces in Streamlit to ensure keyboard accessibility. Provide example-based guidance in `st.info` blocks for all search/filtering empty states.

**Learning:** Emojis used for sentiment feedback in `st.markdown` are often ignored by screen readers. Wrapping them in `<span role="img" aria-label="sentiment">...</span>` provides essential context for accessible UI.
**Action:** Ensure all decorative or status-indicating emojis in Streamlit apps are wrapped in appropriate ARIA-labeled HTML spans.
