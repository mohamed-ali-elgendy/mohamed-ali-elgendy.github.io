# Mohamed Ali Elgendy · Data Analyst Portfolio

Personal portfolio website: **https://mohamed-ali-elgendy.github.io**

Data Analyst | Business Intelligence. Case studies covering ETL, data modeling, Power BI dashboards and customer analytics, built on real projects.

## What's inside

| Section | Content |
|---|---|
| Home | Introduction, headline numbers, CV download, GitHub and LinkedIn |
| About | Summary, education, background and career interests |
| Skills | 7 groups of skills used in real projects |
| Projects | 4 case studies + more work |
| Experience | Digital Kafr El-Sheikh Initiative, Corona internship, FAI training |
| Certifications | ITI, NTI, EraaSoft, DEPI and more |
| Contact | Email, LinkedIn, GitHub |

**Case studies:** Kafr El-Sheikh Governorate Data Portal · RFM Segmentation for Refrigerator Placement · Commercial Sales Intelligence Dashboard · MTA Ridership Analytics.

## Tech stack

Plain **HTML, CSS and JavaScript**, generated from one data file by a small Python script. No framework, no build tools, no npm.

- Fast: static pages, WebP images (all screenshots ≈ 1.4 MB in total), lazy loading
- SEO: one real HTML page per case study, meta descriptions, Open Graph tags, `sitemap.xml`, `robots.txt`
- Responsive: desktop, tablet and mobile
- Dark / light theme (follows the system, with a toggle)
- Accessible: semantic sections, skip link, keyboard-friendly lightbox, reduced-motion support

## Project structure

```
├── index.html                 # generated: home page
├── projects/*.html            # generated: one page per case study
├── 404.html, sitemap.xml, robots.txt   # generated
├── data/site.json             # ← all content lives here
├── build.py                   # generator (Python 3, standard library only)
└── assets/
    ├── css/style.css
    ├── js/main.js             # theme, menu, scroll reveal, lightbox
    ├── img/                   # WebP screenshots, ETL diagram, favicon, og-cover
    └── cv/Mohamed_Ali_Elgendy_CV.pdf
```

## Update the content

1. Edit `data/site.json` (text, skills, projects, certifications).
2. Put new screenshots in `assets/img/` (WebP or PNG, ~1400 px wide).
3. Rebuild:

```bash
python build.py
```

4. Preview locally:

```bash
python -m http.server 8000
# open http://localhost:8000
```

To add a project, copy one object inside `"projects"` in `site.json`, change its `slug`, text and images, and run `python build.py`. Its card and its case-study page are created automatically.

To update the CV, replace `assets/cv/Mohamed_Ali_Elgendy_CV.pdf` (keep the same file name).

## Deploy

### GitHub Pages (recommended)

1. Create a **public** repository named exactly `mohamed-ali-elgendy.github.io`.
2. Push this folder to its `main` branch.
3. Repository **Settings → Pages → Build and deployment → Source: Deploy from a branch → `main` / `(root)`**.
4. After 1–2 minutes the site is live at `https://mohamed-ali-elgendy.github.io`.

`.nojekyll` is included so GitHub serves the files as they are.

### Vercel (alternative)

1. Import the repository at vercel.com → **Add New → Project**.
2. Framework preset: **Other**. Build command: *(empty)*. Output directory: `.`
3. Deploy. If you use a different domain, update `"url"` in `data/site.json` and run `python build.py` so canonical links and the sitemap match.

---

© 2026 Mohamed Ali Elgendy
