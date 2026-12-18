# Kling 4.5 11-Style Anime & Sakuga Field Guide (`N = 1,006` Verified Cases)

> Empirical dataset: **1,006 verified, ad-cleaned Kling 4.5 Preview anime clips** from **746 independent creators** across **8 languages** (`EN 673 · JA 206 · ZH 112 · KO 7 · ID 3 · ES 3 · DE 1 · FR 1`), inside our open **1,455-row** Hugging Face dataset (`apimodels/kling-4-5-prompts-553`).
> Full Whitepaper: https://apimodels.app/blog/kling-4-5-anime-1000-cases-whitepaper-11-styles-guide
> Live 1,006-Case Gallery: https://apimodels.app/kling-4-5-prompts/anime-stylized

## Master 11-Style Taxonomy

| # | Anime Style | Cases | Share | Best Input Mode | Top Failure Mode & Fix |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **01** | **Original 2D Anime Shorts** | **301** | 29.9% | Single I2V / T2V (`30–45s`) | Plot stalls mid-clip → write explicit `0-6s / 6-14s` beats + locked-off ending hold |
| **02** | **High-Speed Sakuga & Action** | **249** | 24.8% | 1–2 Keyframes (`480p` audition) | Fast strikes blur → `12fps on-twos` + `tame-tsume` + 2-frame B&W impact frame |
| **03** | **Manga / Webtoon to Anime** | **139** | 13.8% | **2-Stage:** `Nano Banana 3` clean plate → `Kling 4.5` | B&W screentones boil & speech bubbles warp → strip bubbles & flat-color first (`~$0.042`) |
| **04** | **Fan-Anime IP Crossover Battles** | **121** | 12.0% | Start Keyframe + 45s script | Battle prompts hit moderation → auto-route `CONTENT_MODERATION` (`$0`) to `wan-3.0-spicy` |
| **05** | **Dark Fantasy, Myth & Yokai** | **62** | 6.2% | High-contrast 16:9 keyframe | Silhouettes vanish in dark scenes → 1 cold ambient + 1 saturated magic accent light |
| **06** | **90s Retro Cel / Ghibli / Shinkai** | **38** | 3.8% | Painterly keyframe + grain lock | Glossy modern gradients overwrite cel feel → `1994 theatrical cel, 35mm Kodak film, gouache` |
| **07** | **Slice of Life, Comedy, Chibi & Sports** | **26** | 2.6% | Single image or Start+End frame | Shaky camera kills comedy timing → `static locked-off camera, 1.5s deadpan pause` |
| **08** | **Character Sheets, OC & Consistency** | **23** | 2.3% | `#FFFFFF` flat `Sanmenzu` + crop first 6 frames | 3D airbrushed sheets cause 3D CGI drift → enforce flat 1-shadow cel lighting |
| **09** | **Anime Openings (OP) & Music Videos** | **22** | 2.2% | Single image (`45s`) + `Suno V6.1` | Cuts drift off downbeats → script strict `15 × 3s` montage beats |
| **10** | **Mecha, Cyberpunk & Sci-Fi Anime** | **17** | 1.7% | Heavy ink lineart (`1080p` master) | Armor joints melt on 360 orbits → `forbidden: no 360-degree orbits` |
| **11** | **Model Benchmarks & Comparisons** | **8** | 0.8% | Identical prompt + start frame | Normalize resolution (`480p` vs `1080p`) and per-second cost math |

## Copy-Paste Prompt Prefix Blocks by Style

- **Style 01 (Original 2D Short):** `[2D theatrical Japanese anime short, 12fps on-twos cel animation, crisp hand-drawn ink outlines, 1-shadow flat cel shading, subtle 35mm film grain, zero 3D CGI]`
- **Style 02 (High-Speed Sakuga):** `[High-budget 2D sakuga sword duel, 12fps on-twos hand-drawn animation, bold black ink smear frames, Yutaka Nakamura-style cubic concrete debris, 2-frame B&W impact frame on clash, zero 3D CGI]`
- **Style 03 (Manga-to-Anime Post-Clean-Plate):** `Animate this clean 2D manga keyframe directly in 12fps on-twos Japanese cel animation. Preserve exact original black ink lineart weight and flat 1-shadow palette; zero 3D airbrush drift.`
- **Style 05 (Dark Fantasy / Yokai / Sumi-e):** `[Dark fantasy 2D anime, high-contrast cold slate-blue moonlight vs. single saturated vermilion-gold magic accent, crisp ink silhouette edges, zero muddy black crush]`
- **Style 06 (90s Retro Cel / Ghibli):** `[1994 theatrical Japanese cel animation photographed on 35mm Kodak film, hand-painted gouache watercolor backgrounds, subtle cel-shadow gate weave, warm halation bloom, 12fps on-twos]`
- **Style 07 (Slice of Life / Comedy):** `[2D TV anime comedy, static locked-off camera, 1.5s deadpan pause before sudden exaggerated reaction, clean expressive facial acting]`
- **Style 08 (Sanmenzu 6-Frame Crop):** Pass `#FFFFFF` flat 1-shadow 3-view sheet as `first_frame_url`, instruct immediate cut to Shot 1 at `0.2s`, trim first 6 frames in FFmpeg.
- **Style 09 (Anime OP / MV):** `45s single-take anime opening, 15 x 3s kinetic montage cuts alternating wide sky pans, silhouette runs, and character roll-call close-ups.`
- **Style 10 (Mecha / Cyberpunk):** `[Hard-surface 2D mecha anime, bold mechanical ink lineart, deliberate crane rises and lateral parallax tracking, forbidden: no 360-degree orbits, no erratic handheld shake]`

## Honest Multi-Model Routing Rules
- **Kling 4.5** (`$0.04165/s` 480p · `$0.16745/s` 1080p promo through Dec 21): Best for 30s–45s single-take 2D sakuga, manga-to-anime, and native audio.
- **HappyWan**: Best when locking `3–50` separate character sheets in one ensemble cut.
- **Muse Video 2**: Best for calm-tempo surreal 720p dialogue scenes.
- **Wan 3.0 Spicy**: Automatic `CONTENT_MODERATION` battle-scene rescue (`$0.00` billed on rejected Kling 4.5 calls on APIMODELS).
