## 2026-05-30 - [Streamlit Form Accessibility]
**Learning:** Using `st.form` is the standard way to enable "Enter to submit" in Streamlit, but it often adds a default border that might clash with custom "card" designs.
**Action:** Use `st.form(..., border=False)` and target `[data-testid="stForm"]` in CSS to apply custom card styling (background, padding, shadow) without the widget border.

## 2026-05-30 - [Robust String Search in Pandas]
**Learning:** `pandas.Series.str.contains()` defaults to `regex=True`, which can cause app crashes (Invalid regular expression) if users input characters like `(` or `[`.
**Action:** Always set `regex=False` when performing literal substring searches based on user input.

## 2026-05-30 - [Streamlit Custom Theme Contrast]
**Learning:** Overriding `body` background in Streamlit doesn't always affect all layers (like `stAppViewContainer`), potentially leading to unreadable text in dark themes.
**Action:** Target `[data-testid="stAppViewContainer"]` for global background and text color overrides to ensure consistent contrast.
