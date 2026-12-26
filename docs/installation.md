# Install Feynman AI

Start with a local copy of the source tree. If you downloaded a ZIP, extract it
first. Open a terminal in the folder containing README.md. Hidden folders must
be included. The skill needs a compatible host and no additional runtime packages.

## Use this repository directly

Open the repository root in Codex. The skill is already under
`.agents/skills/feynman-ai/`. In the CLI or IDE extension, type `$` and select
`feynman-ai`, or use `/skills`. Try this in a new conversation.

```text
$feynman-ai Quick check. I think a stack removes the first item added.
```

Look for feedback about removal order and one small reasoning step. If the
skill is missing, check the path below and restart Codex. Explicit selection
avoids relying on automatic matching. See [OpenAI's skills guide](https://developers.openai.com/codex/skills/).

## Copy into a project or install personally

Choose **one** destination. For a project, replace the sample path with an
existing project root. For personal use across projects, replace the first
line with `$root = $HOME` in PowerShell or `root="$HOME"` in a shell. Other
hosts may read this shared personal location too. Avoid duplicate installs.

Run one block from the Feynman AI source root. Each creates a new destination
directory before copying. An existing destination stops the copy. Only the
skill folder is installed. Keep the [MIT notice](../LICENSE) with redistributions.

### Windows PowerShell

```powershell
$root = 'C:\Projects\my-project'
& {
    $ErrorActionPreference = 'Stop'
    $src = '.agents/skills/feynman-ai'
    if (!(Test-Path -LiteralPath $root -PathType Container)) { throw 'Check the project path.' }
    if (!(Test-Path -LiteralPath "$src/SKILL.md" -PathType Leaf)) { throw 'Check the source folder.' }
    $parent = Join-Path $root '.agents/skills'
    $dest = Join-Path $parent 'feynman-ai'
    [System.IO.Directory]::CreateDirectory($parent) | Out-Null
    New-Item -ItemType Directory -Path $dest | Out-Null
    Copy-Item -LiteralPath "$src/SKILL.md","$src/references","$src/assets" -Destination $dest -Recurse
}
```

### macOS or Linux

```sh
root="$HOME/projects/my-project"
src=.agents/skills/feynman-ai
dest="$root/.agents/skills/feynman-ai"
test -d "$root" && test -f "$src/SKILL.md" &&
  mkdir -p "$root/.agents/skills" &&
  mkdir "$dest" &&
  cp -R "$src/." "$dest/"
```

Open the destination project and use the same Codex prompt. Check for these
four files if detection or assessment fails.

```text
.agents/skills/feynman-ai/
├── SKILL.md
├── assets/session-report.md
└── references/
    ├── assessment-rubric.md
    └── teaching-strategies.md
```

## Google Antigravity App (unverified)

[Google's skills guide](https://antigravity.google/docs/skills/) documents
the same workspace and shared personal locations. Use either copy block above,
open the workspace in the app and select `/feynman-ai` in the composer.
A same-named skill in `~/.gemini/config/skills/` takes precedence over the shared
personal copy. This project has no Antigravity runtime results.

## Update or uninstall

For a copied installation, find the exact folder shown above under the chosen
root. Move only `feynman-ai` outside any skills directory as a backup. For an
update, run the copy block from the new source and verify discovery before
discarding the backup. For removal, leave the folder outside discovery paths.
Preserve sibling skills and any local edits. If using the repository directly,
open a fresh source copy to update or close the workspace to stop using it.
