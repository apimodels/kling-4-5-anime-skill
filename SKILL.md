---
name: kling-4-5-anime-director
description: >-
  2D Anime, Sanmenzu 3-view turnaround, 12fps on-twos Japanese sakuga prompt engineering, 52K JSON timecoded director scripting, and 2-stage B&W Manga-to-Anime ($0.167 cel color + native Japanese voice) workflow for Kuaishou Kling 4.5 (kling-4.5 / kling-4.5-preview) via APIMODELS API or Creator MCP. Use when directing 2D anime clips, animating black-and-white manga or webtoon panels, eliminating 60fps 3D CGI drift, or automating 480p-draft-to-1080p video pipelines.
---

# Kling 4.5 2D Anime & Manga-to-Anime Director Skill

Turn Claude Code, Cursor, Codex, or Antigravity into a theatrical Japanese 2D anime & manga-to-anime director powered by **Kling 4.5** (`kling-4.5` / `kling-4.5-preview`) and **Nano Banana 3** (`nano-banana-3`) on a single non-expiring pay-as-you-go API key (`https://apimodels.app`, or hosted MCP `https://api.apimodels.app/mcp`).

For the full 10-term Japanese-to-English sakuga & `Satsuei` compositing table, read [references/sakuga-token-dictionary.md](./references/sakuga-token-dictionary.md).

---

## Core Engineering Rules (Preventing 60fps 3D CGI Slop)

1. **Pure `#FFFFFF` Flat-Lit 1-Shadow `Sanmenzu` (3-View Turnaround) Lock:**
   - Never feed rim-lit or gradient-background wallpaper illustrations into `first_frame_url` for 180-degree camera orbits (`mawarikomi`) — rim highlights bake into skin pigment and warp faces.
   - Generate a clean 3-view turnaround sheet first (`nano-banana-3`, `$0.02/1K`):
     ```text
     2D anime character model sheet (sanmenzu), full-body front view, side profile view, and back view standing side-by-side on a pure solid #FFFFFF white background, crisp uniform black ink lineart, flat studio lighting with zero rim light and zero ambient gradient, strict 2-tone cel shading (1 base color + 1 hard-edge shadow layer), neutral A-pose, consistent eye proportions and outfit details across all three angles, zero 3D rendering.
     ```
2. **Enforce `12fps on-twos` (`2コマ打ち`) Timing Prefix:**
   - Never prompt `"smooth 60fps"` or `"8K photoreal Unreal"`. Always anchor the style header:
     `[2D hand-drawn cel anime, 12fps on-twos timing, crisp black ink lineart, 1-shadow flat cel shading, zero 3D CGI]`
3. **2-Stage Clean-Plate B&W Manga-to-Anime (`$0.167` inside `$0.20` Free Trial):**
   - Never pass raw halftone screentone manga with speech bubbles straight into I2V.
   - **Stage 0 (`nano-banana-3`, `~$0.042`):** Strip speech bubbles, text, and SFX lettering, reconstruct covered background art, preserve original ink lineart, and apply flat 1-shadow cel color in `16:9`.
   - **Stage 1 (`kling-4.5` `480p` Sample Mode, `$0.04165/s` promo through Dec 21, 2026 / 15% below Kling official `$0.049/s`; `3s = $0.125`):** Animate the clean cel keyframe with quoted Japanese/English dialogue.
   - **Stage 2 (`draft_task_id` 14-day `1080p` Promotion, `$0.16745/s` promo):** Promote only approved takes (`51s` measured turnaround, zero motion re-roll, `-65.1%` COGS across 10 takes).
4. **52,000-Char JSON Director Script (`continuity_locks.headcount`):**
   - For 15s–45s sequences, multi-character cuts, or timed transformations (`12.0s` armor shift), pass structured JSON directly inside `prompt` with explicit `continuity_locks.headcount` and `spatial_axis` (`screen-left` / `screen-right`).
5. **Automatic `CONTENT_MODERATION` Battle-Scene Rescue (`$0.00` on rejected attempts):**
   - If intense swordplay or explosion wording triggers `CONTENT_MODERATION`, APIMODELS bills `$0.00`. Automatically route the clean keyframe to `wan-3.0-spicy` (`480p`, mirror output within 1 hour for privacy) or soften phrasing.

---

## Quick Run via Included Zero-Dependency Python CLI

```bash
export APIMODELS_API_KEY="sk-..."

# 1) B&W Manga Panel -> Clean Cel Keyframe -> 4s 480p Kling 4.5 Anime Draft
python3 scripts/kling45_anime_runner.py \
  --image-url "https://your-cdn.example.com/manga-panel.png" \
  --bw-manga \
  --duration 4 \
  --prompt 'Rainy rooftop tame stillness, explosive tsume katana dash with obake smears, 2-frame monochrome Kanada flash, close-up speaking: "これが新時代の作画！"'

# 2) Promote winning 480p draft_task_id to frame-locked 1080p master (within 14 days)
python3 scripts/kling45_anime_runner.py --upgrade-draft "cmx_your_480p_task_id"
```

## Live Web Studios & Ecosystem
- Interactive 2-Stage Manga-to-Anime Studio: https://apimodels.app/manga-to-anime
- Interactive 2D Anime & Sanmenzu Studio: https://apimodels.app/kling-4-5-anime
- Official ComfyUI Registry Node (`v1.1.0`): `comfy node install comfyui-kling-4-5` (https://registry.comfy.org/publishers/apimodels/nodes/comfyui-kling-4-5)
- Official n8n Community Node: `@apimodels/n8n-nodes-apimodels` (https://www.npmjs.com/package/@apimodels/n8n-nodes-apimodels)
- Hosted Creator MCP Server: `https://api.apimodels.app/mcp`
