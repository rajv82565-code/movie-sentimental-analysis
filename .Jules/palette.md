## 2025-05-14 - Streamlit Alert Contrast in Dark Themes
**Learning:** Default Streamlit alert components (`st.info`, `st.warning`) often use colors that have poor contrast when a custom dark background is applied via CSS, as they may inherit or use hardcoded colors that assume a light theme.
**Action:** Use high-specificity CSS targeting `[data-testid="stNotification"]` and its children to force readable text and background colors when implementing custom dark modes in Streamlit.
