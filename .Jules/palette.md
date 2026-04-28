## 2025-05-15 - Streamlit Search UX & Accessibility
**Learning:** Chaining multiple `sed` or `cat` commands in a single `run_in_bash_session` can cause collective output truncation (at 1000 chars), leading to plan rejections for 'Exploration Rule' violations. Use distinct, small-range calls to verify specific code sections.
**Action:** Always use targeted, non-overlapping `sed` ranges in separate tool calls for large files.

**Learning:** In Streamlit, wrapping inputs in `st.form` enables the 'Enter to submit' behavior, which is a core user expectation for search interfaces. However, it requires switching from `st.button` to `st.form_submit_button`.
**Action:** Use `st.form(border=False)` to improve search intuition without altering the visual design.

**Learning:** ARIA live regions (`role="status"`, `aria-live="polite"`) in Streamlit must be implemented via `st.markdown(..., unsafe_allow_html=True)` to ensure screen readers announce dynamic content updates like search results.
**Action:** Wrap result summaries in semantic HTML with ARIA attributes to improve accessibility for visually impaired users.
