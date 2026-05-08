## 2026-05-08 - [Streamlit Accessible Live Regions]
**Learning:** In Streamlit, when implementing accessible live regions with `role='status'`, using `st.columns` causes children to be rendered in separate container divs, which may break the screen reader's perception of a single contiguous status update.
**Action:** Use raw HTML with flexbox styling inside a single `st.markdown` call to keep the status region content unified and semantic.

## 2026-05-08 - [Enter-to-submit in Streamlit]
**Learning:** Streamlit apps often lack keyboard submission for search inputs. Wrapping input and button in `st.form(..., border=False)` enables "Press Enter to submit" without adding unwanted visual clutter.
**Action:** Always wrap search/login interactions in `st.form` to meet basic accessibility and UX expectations for keyboard users.
