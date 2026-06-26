# Get a public URL for these pages (pick one, ~2 min)

Meta needs **public https URLs** for Privacy Policy, Data Deletion, and Terms. The 4 HTML files
here are static — host them anywhere.

## Easiest: Netlify Drop (no account/build needed)
1. Go to https://app.netlify.com/drop
2. Drag this whole `app-review` folder onto the page.
3. You instantly get a URL like `https://random-name.netlify.app`. (Optionally rename it in Site settings.)
4. Your pages are then:
   - `https://<site>.netlify.app/` (demo)
   - `https://<site>.netlify.app/privacy-policy.html`
   - `https://<site>.netlify.app/data-deletion.html`
   - `https://<site>.netlify.app/terms.html`

## Alternative: GitHub Pages
1. New repo → upload these files → Settings → Pages → deploy from `main` / root.
2. URL: `https://<user>.github.io/<repo>/privacy-policy.html`

## Then
Put those URLs into **App Dashboard → Settings → Basic** (Privacy Policy URL, User Data Deletion =
"Data Deletion Instructions URL", Terms of Service URL, App Domains), and into the screencast.
See `00_SUBMISSION.md`.
