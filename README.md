# Enosh Aji — Portfolio

This repository contains a simple static portfolio site. Use the instructions below to publish it to GitHub and deploy to Netlify.

Quick steps

- Initialize & commit locally (already done if you followed the instructions below).
- Create a GitHub repository and push the `main` branch.
- On Netlify, either connect the GitHub repo for continuous deploys or deploy directly with the Netlify CLI.

GitHub (option A — `gh` CLI)

1. Create and push (if you have `gh` installed and authenticated):

```
gh repo create enosh-portfolio --public --source=. --remote=origin --push
```

GitHub (option B — manual)

1. Create a new repository on GitHub via the website.
2. Run:

```
git remote add origin https://github.com/<your-username>/<repo>.git
git push -u origin main
```

Netlify — Connect GitHub (recommended)

1. Sign in to Netlify and choose "New site from Git".
2. Authorize GitHub, pick the repository, and set the build/publish settings.
   - For this static site: `Publish directory` = `.`

Netlify — Direct deploy (Netlify CLI)

1. Install Netlify CLI: `npm i -g netlify-cli`
2. Login: `netlify login`
3. Deploy: `netlify deploy --prod --dir=.`

Files added

- [README.md](README.md)
- [.gitignore](.gitignore)
- [netlify.toml](netlify.toml)

If you want, I can create the GitHub repo for you (requires a GitHub token or `gh` CLI auth), and/or connect Netlify automatically (requires Netlify auth). Tell me which you'd like me to attempt next.
