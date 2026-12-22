# Setup

1. Clone `Nessrinee/Nessrinee` and save a copy of your current `README.md`.
2. Unzip these files into the repo root, including the hidden `.github` folder. Commit and push.
3. In the **Actions** tab, check that "Update profile animations" succeeded (use **Run workflow** if it didn't start).
4. If the push step fails with a 403: Settings → Actions → General → Workflow permissions → **Read and write permissions**, then re-run.
5. Open github.com/Nessrinee. The activity card and snake appear once the `output` branch exists.

## Editing
Change the text in `scripts/build.py`, run `python3 scripts/build.py`, and commit `README.md` and `assets/`.

## Services and tokens
- GitHub Actions, with the built-in `GITHUB_TOKEN`. No secrets to add.
- `Platane/snk` action for the snake.
- Simple Icons (CC0), embedded in the SVGs.
- No third-party stats or badge services.

GitHub may pause scheduled workflows in a repository with 60 days of no activity; re-enable it in the Actions tab.
