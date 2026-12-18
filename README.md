# Kling 4.5 2D Anime & Manga-to-Anime Agent Skill

Installable **Agent Skill** for Claude Code, Cursor, Codex, and Antigravity that turns your AI coding assistant into a theatrical 2D Japanese anime & B&W manga-to-anime director using **Kling 4.5** (`kling-4.5` / `kling-4.5-preview`) and **Nano Banana 3** (`nano-banana-3`).

```bash
npx skills add apimodels/kling-4-5-anime-skill
```

## What's Inside

- **`SKILL.md`** — Battle-tested rules distilled from 553 X Kling 4.5 clips (`11.6M+` views, `202` anime cuts):
  - Pure `#FFFFFF` flat-lit 1-shadow **`Sanmenzu`** (3-view turnaround) prompt to eliminate 180-degree face distortion
  - **10-Term Japanese `12fps on-twos` (`2コマ打ち`) Sakuga & `Satsuei` Compositing Dictionary** (`references/sakuga-token-dictionary.md`)
  - **52,000-char JSON Director Script** with `continuity_locks.headcount` & mid-clip transformation timing
  - **2-Stage B&W Manga -> Clean-Plate Cel Color (`$0.042`) -> Voiced 2D Anime (`$0.125/3s` = `$0.167` total, covered by the `$0.20` free signup trial)**
- **`scripts/kling45_anime_runner.py`** — Zero-dependency Python CLI supporting 2-stage B&W manga colorization, `480p` draft auditions (`$0.04165/s` promo through Dec 21, 2026 — 15% below Kling official API), automatic `CONTENT_MODERATION -> wan-3.0-spicy` battle-scene rescue (`$0` billed on rejected attempts), and 14-day `draft_task_id` 1080p master promotion (`$0.16745/s`).

## Official Ecosystem Links

- **2-Stage Manga-to-Anime Studio:** https://apimodels.app/manga-to-anime
- **2D Anime & Sanmenzu Studio:** https://apimodels.app/kling-4-5-anime
- **Official ComfyUI Registry Node (`v1.1.0`, 0 GB local video VRAM):** https://registry.comfy.org/publishers/apimodels/nodes/comfyui-kling-4-5
- **Official n8n Community Node (SLSA verified):** https://www.npmjs.com/package/@apimodels/n8n-nodes-apimodels
- **553 Kling 4.5 Prompts Open Dataset (Hugging Face):** https://huggingface.co/datasets/apimodels/kling-4-5-prompts-553
- **Hosted Creator MCP Endpoint:** `https://api.apimodels.app/mcp`

## License

MIT
