## 2025-05-14 - Playwright Strict Mode with Streamlit Help Tooltips
**Learning:** Using `page.get_by_label()` in Playwright can cause strict mode violations in Streamlit apps when a widget has a `help` parameter, as both the input and the help button may share the same label or aria-label.
**Action:** Use `page.get_by_role("textbox", name="...")` or similar specific role-based locators to target the correct element when tooltips are present.

## 2025-05-14 - Repository Hygiene for Python/Streamlit
**Learning:** Streamlit and Python execution generates `__pycache__` and `.pyc` files which should not be included in PRs to avoid repository clutter and environment-specific issues.
**Action:** Always check for and remove binary artifacts and temporary logs/screenshots before submitting a PR.
