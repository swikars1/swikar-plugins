# swikar-plugins

A Claude Code / Cowork plugin marketplace.

## Add this marketplace

```
/plugin marketplace add swikarsharma/swikar-plugins
```

(Replace `swikarsharma` with your GitHub username if the repo lives elsewhere.)

## Plugins

### ai-shorts-factory

Turn a rough idea into a finished 9:16 YouTube Short — brief, script, shot list, images,
clips, audio, edit and upload metadata. Stops short of publishing.

```
/plugin install ai-shorts-factory@swikar-plugins
```

Requires the Higgsfield connector (`https://mcp.higgsfield.ai/mcp`) and ffmpeg.
See [plugins/ai-shorts-factory/README.md](plugins/ai-shorts-factory/README.md) for the
full pipeline, credit costs and self-test.

## Adding another plugin later

1. Drop the plugin directory under `plugins/<name>/` (it needs its own
   `.claude-plugin/plugin.json`).
2. Append an entry to `plugins` in `.claude-plugin/marketplace.json` with
   `"source": "./plugins/<name>"`.
3. Commit and push. Users pick it up with `/plugin marketplace update`.

Bump a plugin's `version` on every release — users only receive updates when that
string changes.
