## 2025-05-14 - Localized "Enter to Submit" in Streamlit
**Learning:** Using `st.form(border=False)` allows developers to enable the "Enter to submit" keyboard shortcut without introducing unwanted visual clutter like borders or padding. This satisfies user expectations for quick interactions while maintaining a clean, minimal UI.
**Action:** Always wrap input/button pairs in a form in Streamlit apps to ensure keyboard accessibility and intuitive submission, especially for search or analysis features.

## 2025-05-14 - Example-Driven Empty States
**Learning:** Providing a bulleted list of valid search examples when a query returns no results significantly reduces user frustration and increases discoverability. It transforms a "dead end" into a guided experience.
**Action:** Implement helpful suggestions in empty states for all dataset-driven search interfaces.
