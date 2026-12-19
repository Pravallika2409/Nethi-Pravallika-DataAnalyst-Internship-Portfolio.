# How to publish this portfolio (about 20 minutes)

1. **Replace placeholders.** In every file search for `YOUR-USERNAME`, `YOUR-LINKEDIN` and `PASTE-LINK` and replace them (VS Code: Ctrl+Shift+F).
2. **Create the repository** on GitHub named `NethiPravallika-DataAnalyst-Internship-Portfolio` (Public, no README, because this folder already has one).
3. **Upload from your computer:**
   ```bash
   cd NethiPravallika-DataAnalyst-Internship-Portfolio
   git init
   git add .
   git commit -m "Final internship portfolio"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/NethiPravallika-DataAnalyst-Internship-Portfolio.git
   git push -u origin main
   ```
   No Git? Use GitHub's "Add file → Upload files" and drag the folder contents in.
4. **Turn on the website:** repository Settings → Pages → Source: *Deploy from a branch* → Branch `main`, folder `/ (root)` → Save. After a minute your site is at `https://YOUR-USERNAME.github.io/NethiPravallika-DataAnalyst-Internship-Portfolio/`.
5. **Create the four task repositories** (names are in the README table). Put each `task-*` folder's files in its own repository, plus `data/` and its README.
6. **Build the Task 3 dashboard** (Power BI or Looker Studio, see the Task 3 PDF) and add its link.
7. **Record the videos**, upload to LinkedIn or YouTube (unlisted), and add links.
8. **Work through** `final-review/REVIEW_CHECKLIST.md`, then publish `linkedin/linkedin_post.md`.
