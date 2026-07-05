# Pushing this module to GitHub

I can't push to GitHub directly from this environment (no network access here), so run these
on your machine after downloading and unzipping the project:

```bash
cd CommunityIQ-AI
git init
git remote add origin https://github.com/Deepthi-Nadar/CommunityIQ-AI.git
git add .
git commit -m "Initial project setup (frontend + backend + DB)"
git branch -M main
git push -u origin main
```

If the remote repo already has commits (e.g. a README from GitHub's UI), pull first:

```bash
git pull origin main --allow-unrelated-histories
```

For every future module, the same pattern applies:

```bash
git add .
git commit -m "<module name>"
git push origin main
```

I'll give you the exact commit message to use at the end of each module.
