# Plugins, skills and the update flow

How the `iran-mcp` plugin marketplace is built, which agents can use it, and what happens when a server changes.

## What gets generated

`python scripts/catalog.py` writes everything below from the submodules in `servers/` (and, for a hosted server, the server card it publishes). Never edit these by hand.

```
.claude-plugin/marketplace.json        the `iran-mcp` marketplace: one entry per plugin
plugins/<name>/                        one plugin per server (147)
  .claude-plugin/plugin.json           plugin version and pinned MCP command or hosted URL
  skills/<name>/SKILL.md               when to use the server, its tools, its rules
plugins/iran-<bundle>/                 bundles (29): a manifest with `dependencies` and nothing else
  .claude-plugin/plugin.json
```

- `<name>` is the package name without `-mcp` (`digikala`, `30book`, ...).
- A server plugin's version has the form `<version>+skill.<hash>`. The first part identifies the published Python
  package or the hosted server's `server.json` version. The suffix tracks the generated skill, so instructions can
  update between server releases. Python packages run with `uvx <package>@<version>` without the suffix.
- `iran-all` includes the 144 servers that do not require credentials. The other 28 bundles group related servers.
  `iran-food`, `iran-shopping`, `iran-beauty`, `iran-fashion`, `iran-classifieds`, `iran-cars`, `iran-travel`, `iran-maps`,
  `iran-health`, `iran-books`, `iran-learning`, `iran-jobs-bundle`, `iran-freelance`, `iran-software`, `iran-prices`,
  `iran-stocks`, `iran-economy`, `iran-news-bundle`, `iran-media`, `iran-events`, `iran-law`, `iran-reference`,
  `iran-community`, `iran-research`, `iran-sports`, `iran-entertainment`, `iran-video` and `iran-calendar`. `payping`, `bale` and
  `swapwallet` act on the user's own account, so no bundle includes them.
- Bundles have no `version`. Claude Code then versions them by git commit, so a changed member list reaches users.
- `skill_guidance()` reads Persian descriptions from `README.fa.md` and starting tools from `AGENTS.md`.
  `skill()` selects up to three read-only starting tools and includes the exact command or URL. `NOTES` adds
  site-specific guidance. Tool names come from the server code or the hosted server card.
  If a server publishes its own `skills/<key>/SKILL.md`, the generator preserves its rules. Install either
  `swapwallet@iran-mcp` or `swapwallet@swapwallet` to avoid duplicate servers.

Check after every change:

```bash
python scripts/catalog.py
python -m unittest discover -s scripts
claude plugin validate .            # must end with "Validation passed" (bundle "no version" warnings are expected)
```

## Compatibility

Skills are the portable part: every agent below reads `SKILL.md`. The MCP server and the bundles depend on the
agent's plugin system.

| Agent | Install | Skill | MCP server | Bundles | Status |
|---|---|---|---|---|---|
| Claude Code (CLI, desktop, VS Code) | `claude plugin install <name> --marketplace sepehr071/iran-mcp` | yes | yes | yes | Tested |
| Grok Build | `grok plugin marketplace add sepehr071/iran-mcp`, then `grok plugin install <name>@<marketplace> --trust` | yes | detected | no | Tested (grok 1.0.45) |
| GitHub Copilot CLI | `copilot plugin marketplace add sepehr071/iran-mcp`, then `copilot plugin install <name>@iran-mcp` | likely | likely | unknown | Docs only |
| Codex CLI | `npx skills add sepehr071/iran-mcp -a codex` + MCP config | yes | manual | no | Docs only |
| Cursor | `npx skills add ... -a cursor` + MCP config | yes | manual | no | Docs only |
| Antigravity (IDE and CLI) | `npx skills add ... -a antigravity` (or `-a antigravity-cli`) + `mcp_config.json` | yes | manual | no | Docs only |
| Gemini CLI, OpenCode, Windsurf, Cline, ~60 more | `npx skills add sepehr071/iran-mcp` (pick skills and agents) | yes | manual | no | Tested (skill discovery only) |

Notes:

- **Grok Build** reads `.claude-plugin/marketplace.json` as is. A marketplace added from a local path registers
  under its folder name, which can differ from `iran-mcp`. Run `grok plugin marketplace list` to see the name.
  It installs a single plugin with its skill and MCP server. It ignores `dependencies`, so a bundle installs alone,
  without its members.
- **Copilot CLI** reads `.claude-plugin/marketplace.json` according to GitHub's docs. It supports relative-path
  sources and kebab-case names, which this marketplace uses. Not tested here.
- **Codex CLI** has its own marketplace (`.agents/plugins/marketplace.json`, `.codex-plugin/plugin.json`). Third-party
  reports say it also reads the Claude marketplace for skills, but it registers MCP servers only from a Codex
  manifest. Unverified. Until a Codex manifest is generated, use `npx skills` plus the MCP config.
- **Cursor** reads `.cursor-plugin/marketplace.json` only. Not generated yet.
- **Manual MCP config** is in [`.mcp.json`](.mcp.json) and each skill. Copy the full versioned argument into the client.
  Antigravity uses `mcp_config.json` and Cursor uses `~/.cursor/mcp.json`. With Codex CLI, run
  `codex mcp add digikala -- uvx digikala-mcp@0.6.4` for the v2.7 pin.
  Add Pasavard and SwapWallet by URL. Their skills include client-specific commands.

Native manifests for Codex (`.agents/plugins/`, `.codex-plugin/`) and Cursor (`.cursor-plugin/`) can be generated
by `catalog.py` the same way, if those agents need one-command installs.

## When a server changes in its own repo

The chain from a commit in a server repo to a user's machine:

1. **Server repo**: you push to `main`. To release, bump `version` in `pyproject.toml` and `server.json`, then push a
   `v*` tag. CI publishes to PyPI, the MCP Registry and GitHub Releases.
2. **This repo, nightly** (`.github/workflows/sync.yml`, 03:17 UTC, or run it by hand from the Actions tab):
   `git submodule update --remote` moves every submodule to its latest `main`. Then `catalog.py` and `banner.py`
   regenerate everything, and the bot commits `chore: sync servers to latest` if anything changed.
3. The generator updates the Python package pin when a new release is available and the skill suffix when the skill changes.
4. After the plugin update, Claude Code loads the new instructions. On first use, uv downloads any new package version.

### What each kind of change does

| Change in the server repo | Plugin version | What users get |
|---|---|---|
| Source change without a release | Only the suffix changes if the skill changes | The command stays pinned. Tool lists follow the checked-out source, so publish new tools before syncing. |
| New PyPI release | New package version | The updated server and its skill |
| Version bumped before publication | Existing package pin | For owner-maintained servers, `released()` falls back to the latest published version. External servers must have the reviewed release on PyPI. |
| New or renamed environment variable | Changes when the generated setup changes | The manifest passes required variables as `${VAR:-}`. The server reads optional variables from the user's environment. |
| Updated hosted server | Changes with the published version or skill text | The service changes when its owner deploys. A plugin update refreshes the client instructions. |

### Changes in this repo

| Change | What to do | What users get |
|---|---|---|
| Skill wording, Persian description or starting tools | Regenerate, test and commit | The skill suffix changes. Existing users receive the instructions on their next plugin update. |
| Bundle membership (new server, new category) | Run `catalog.py`, commit | New bundle version. Users get the added plugins at their next update |
| New server | See "Add a server" in `AGENTS.md`. `catalog.py` adds its plugin and bundle membership | A new plugin in `/plugin` Discover. Bundles pick it up at the next update |
| Removed server | Remove it from `SERVERS`, run `catalog.py` | The plugin disappears from the marketplace. Installed copies stay on users' machines until they uninstall it |

### How users receive updates

Claude Code's auto-update is off by default for third-party marketplaces like this one. Users choose one of these:

- **Turn on auto-update once**: `/plugin`, then the **Marketplaces** tab, then `iran-mcp`, then **Enable auto-update**.
  New versions install in the background and load in the next session.
- **Update by hand** with `claude plugin marketplace update iran-mcp`, then `claude plugin update digikala@iran-mcp`
  for each installed plugin. Start a new session or run `/reload-plugins`.
- **Grok Build**: `grok plugin marketplace update`, then `grok plugin update`.

### Why the package version is pinned

The plugin, skill and [`.mcp.json`](.mcp.json) share one exact `uvx` command for each package. A skill revision alone
keeps the same package version. For external projects, the generator only accepts a reviewed release available
on PyPI. See [CONTRIBUTING.md](CONTRIBUTING.md).

For a manual setup, refresh the skill and copy the matching package pin to the client before restarting it.
For example, list the available skills with `npx skills add sepehr071/iran-mcp --list` and install the one you need
with `npx skills add sepehr071/iran-mcp --skill digikala`.

## Release checklist for a server

1. In the server repo: `uv run ruff check .`, `uv run pytest -q`, `uv run pytest -m live -q`.
2. Bump `version` in `pyproject.toml` and `server.json`. Commit, push, tag `v<version>`, push the tag.
3. Wait for the server's release CI to publish on PyPI.
4. Here: run the Sync workflow by hand, or wait for the nightly run. Locally:
   `git submodule update --init --remote && python scripts/catalog.py && python scripts/banner.py`.
5. Run `python -m unittest discover -s scripts` and `claude plugin validate .`, then commit the pins and generated files.
6. Optional smoke test with a throwaway config, so your own settings stay untouched:

   ```bash
   export CLAUDE_CONFIG_DIR=$(mktemp -d)
   claude plugin marketplace add ./
   claude plugin install digikala@iran-mcp
   claude mcp list | grep plugin:          # expect "✔ Connected"
   ```
