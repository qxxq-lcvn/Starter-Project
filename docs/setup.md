# Setup

1. Put your own words in every file and redraw the banners. This needs Python 3 and nothing else.

   ```bash
   python3 tools/corgi_kit.py personalise --username YOUR-USERNAME --repo YOUR-REPO \
     --name "Your Name" --project "Project Name" --tagline "One short line about what it does"
   ```

   The pictures in the issue forms and the pull request template load from your repository, so they appear after this step, once the files are on a branch named `main`.

2. Add the labels. The issue forms use them, so do this before you share the repository.

   ```bash
   bash tools/labels.sh YOUR-USERNAME/YOUR-REPO
   ```

3. Add the social preview card. On GitHub, open the repository's **Settings**, find **Social preview**, and upload one picture from `assets/readme/social-preview/`. GitHub takes one picture per repository, so choose light or dark. The `blank` pictures have room for your own title.

4. Replace the picture in `assets/screenshots/` with a real screenshot.

5. Read `LICENSE` and `assets/LICENSE-ART.md`, and change them if you want different terms.
