# odperez.com — Academic Website & Blog

Built with [Quarto](https://quarto.org/) and designed to host for free on **GitHub Pages** with custom domain `odperez.com` (managed at Squarespace Domains).

## Local Preview

```bash
cd website
quarto preview
```

## Publishing to GitHub Pages (First-Time Setup)

1. Create a new public repository on GitHub under `github.com/omadav`, e.g. `odperez-site` (or `omadav.github.io`).
2. Push this `website/` folder to that repo:
   ```bash
   cd website
   git init
   git add .
   git commit -m "Initial academic website and blog"
   git branch -M main
   git remote add origin https://github.com/omadav/odperez-site.git
   git push -u origin main
   ```
3. On GitHub, go to **Settings → Pages**:
   - **Source**: Deploy from a branch
   - **Branch**: `main`, folder `/docs` → click **Save**
   - **Custom domain**: enter `odperez.com` → click **Save**, then check **Enforce HTTPS** once DNS propagates.

## Connecting `odperez.com` in Squarespace Domains (2 minutes)

1. Open `account.squarespace.com/domains` → click `odperez.com` → **DNS** → **DNS Settings**.
2. Remove the old Google Sites `CNAME` / `A` records (under *Custom Records* or *Squarespace Defaults*).
3. Add these **5 records**:
   - Four **A** records for host `@` pointing to GitHub Pages:
     - `185.199.108.153`
     - `185.199.109.153`
     - `185.199.110.153`
     - `185.199.111.153`
   - One **CNAME** record for host `www` pointing to:
     - `omadav.github.io`
4. Save! Within 10–30 minutes `https://odperez.com` will serve your new site with free HTTPS.

## Adding a New Blog Post

1. Duplicate `posts/_template.qmd` into a new folder, e.g. `posts/2027-01-my-post/index.qmd`, remove `draft: true`, and write in Markdown.
2. Run `quarto render` inside `website/`, commit, and `git push`.
