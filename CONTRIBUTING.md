# Contributing to ARÓM Specialty Coffee

Thank you for helping improve the **ARÓM** digital storefront!

---

## 🌿 Git Branching Strategy

- `feat/feature-name`: New brew guides, origin stories, or menu additions
- `fix/bug-name`: Bug fixes and styling corrections
- `perf/optimization`: Asset compression or CSS optimizations
- `docs/update`: Documentation updates

---

## 💬 Conventional Commits

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```text
feat(journal): add cold brew immersion ratio calculator
fix(i18n): correct Thai translation on Chiang Mai branch hours
perf(css): reduce critical CSS footprint
docs(readme): add schema.org specification table
```

---

## 🛠️ Local Development & Pre-Flight Checklist

1. Edit Python templates in `src/p_*.py` or `src/chrome.py`
2. Run `python src/build.py` to regenerate all HTML pages
3. Start local test server: `python -m http.server 8000`
4. Confirm zero axe-core accessibility errors
