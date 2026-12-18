# Code Club Sonic Pi projects

Music-first coding projects for Code Club (ages 9 to 13), using the free [Sonic Pi web editor](https://sonic-pi.net/code.html) so nothing needs installing.

The first path, **Start a Band**, follows the Code Club "3, 2, 1, Make!" structure:

| Stage | Project | Status |
|---|---|---|
| Explore 1 | Sound Check | Draft |
| Explore 2 | Sirens and Signals | Planned |
| Explore 3 | Sunny or Spooky? | Planned |
| Design 1 | Keyboard Player | Planned |
| Design 2 | Drummer Wanted | Planned |
| Invent | The Big Gig | Planned |

## How it works

```
path.yml                    The path: title, order of projects, stage and blurb
projects/<project>/en/      One project in the Code Club format
  meta.yml                  Title and list of steps
  step_1.md ... step_N.md   One file per step
  quiz1/                    Three quiz questions
  images/                   Pictures used in the steps
  solutions/                Finished Sonic Pi code
tools/build_site.py         Turns every project into web pages
tools/codeclub_render.py    Renders one project
.github/workflows/pages.yml Builds and hosts the site on every push to main
```

You only edit the `.yml` and `.md` files. The pages in `site/` are generated and are not stored in the repository.

## Preview on your computer

```
pip install markdown pyyaml
python3 tools/build_site.py
```

Then open `site/index.html` in a browser.

## Hosting the site

1. In the repository on GitHub, go to **Settings > Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Push to `main`. The site appears at `https://<your-account>.github.io/code-club-sonic-pi-projects/`.

GitHub Pages is free for public repositories. A site built from a private repository is still public to anyone with the address unless you use GitHub Enterprise Cloud.

## Adding a project

1. Copy `projects/sound-check` to `projects/<new-folder>` and rewrite the files.
2. Make sure the folder name matches the one in `path.yml`.
3. Push. The project card on the home page changes from "Coming soon" to a link.

## Licence

Not chosen yet.
