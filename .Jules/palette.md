## 2025-05-15 - Streamlit Accessible Live Regions with Multi-column Layouts
**Learning:** In Streamlit, each call to `st.markdown` or `st.columns` renders as a separate top-level container in the DOM. This means you cannot wrap multiple Streamlit components in a single `aria-live` region by just opening a `div` in one markdown call and closing it in another. The browser will automatically close the tag, resulting in an empty live region.
**Action:** To implement a functional `aria-live` region that contains complex layouts (like columns), use a single `st.markdown(..., unsafe_allow_html=True)` call and define the entire structure using raw HTML and CSS (e.g., Flexbox for columns).

## 2025-05-15 - Robust Substring Search in DataFrames
**Learning:** Using `df['column'].str.contains(user_input)` in pandas can crash the application if the user input contains special regex characters like parentheses or square brackets.
**Action:** Always use `regex=False` in `str.contains()` when performing simple substring searches on user-provided input.
