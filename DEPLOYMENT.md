# Production Deployment Runbook

This guide covers building, verifying, and hosting **ARÓM Specialty Coffee Roasters** on static edge networks.

---

## ⚡ Option 1: Cloudflare Pages (Recommended)

1. Build static HTML pages via Python SSG:
   ```bash
   python src/build.py
   ```
2. Deploy via Wrangler CLI:
   ```bash
   npx wrangler pages deploy . --project-name arom-specialty-coffee
   ```

---

## 🚀 Option 2: GitHub Pages / Vercel / Netlify

1. Connect your repository to Vercel or Netlify.
2. Build Command: `python src/build.py`
3. Output Directory: `.` (Root)

---

## 🐳 Option 3: Dockerized Nginx

```dockerfile
FROM nginx:alpine
COPY . /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

---

## 🔍 Pre-Flight Verification Checklist

- [ ] Execute `python src/build.py` to confirm all 8 HTML files compile cleanly.
- [ ] Test V60 extraction timer on desktop and mobile browsers.
- [ ] Validate all 11 JSON-LD schemas using the [Google Rich Results Test](https://search.google.com/test/rich-results).
- [ ] Confirm 0 accessibility violations using axe-core / Lighthouse audit.
