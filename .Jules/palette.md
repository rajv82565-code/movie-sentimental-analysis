## 2026-07-06 - [Regex Crash Prevention]
**Learning:** Using `str.contains()` on user-provided strings in pandas defaults to regex matching, which causes a runtime crash if the input contains unescaped special characters like `(`.
**Action:** Always set `regex=False` when performing simple substring searches on user input to ensure robustness and prevent unexpected application crashes.
