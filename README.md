# SmallSpace Studio (static site)
Plain HTML/CSS in `site/`. No build step needed to deploy.

## Edit
Open `build.py`, change the CONFIG lines at the top (contact email, Amazon tag, Pinterest verify code, site URL), then run `python build.py`.

## Push to GitHub
1. Create an empty repo on github.com (e.g. smallspace-studio), no README.
2. In this folder:
   git init && git add . && git commit -m "Initial site"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/smallspace-studio.git
   git push -u origin main

## Deploy on Cloudflare Pages
Cloudflare dashboard > Workers & Pages > Create > Pages > Connect to Git > pick the repo.
Build command: (leave empty)   Build output directory: site
After the first deploy, set SITE_URL in build.py to your pages.dev address, rebuild, and push again.
Then claim the site in Pinterest (Settings > Claimed accounts).
