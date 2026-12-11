# murmurfold-info

Public info site for Murmurfold (offline AI chat for Android), served by GitHub Pages at https://murmurfold.kalmarium.com. App source is NOT in this repo.

- `index.html` landing page, `privacy-policy.html`, `robots.txt`, `sitemap.xml`, `CNAME`, `.nojekyll`, `og-image.jpg`, `img/`
- `python -I build_images.py` rebuilds `img/` and `og-image.jpg` from `C:\dev\murmurfold\art\raw`, `C:\dev\murmurfold\store\play` and the real captures in `C:\dev\murmurfold-shots`
- Before launch the hero shows "Coming soon to Google Play" with the tagged Play link. After the app is live, swap that link for the official badge (`img/google-play-badge.png`, already in place, unchanged Google artwork) and add the line "Google Play and the Google Play logo are trademarks of Google LLC."
- Checks: `python -I C:\Users\gabor\.claude\skills\kalmarium-factory\scripts\seo\check_brand.py --sites sites.json murmurfold`, and from `C:\dev\overwatch`: `npx tsx scripts/check-site.ts https://murmurfold.kalmarium.com com.kalmarium.murmurfold` once live
- Art on this site is AI-generated (Azure gpt-image); screenshots are real captures from Android emulators
