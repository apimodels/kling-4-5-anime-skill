# 10-Term Japanese 2D Sakuga & Satsuei Compositing Token Dictionary

Empirical mapping distilled from 553 deduplicated Kling 4.5 X clips (`11.6M+` views, `178` Japanese creators, `202` anime & stylized motion cuts):

| # | Japanese Studio Term | English Kling 4.5 Prompt Token | Visual Artifact Eliminated |
|---|---|---|---|
| 1 | `2コマ打ち` (On-Twos) | `12fps on-twos hand-drawn animation timing, zero 60fps motion interpolation` | Kills soapy, weightless 60fps AI interpolation float |
| 2 | `タメツメ` (Tame-Tsume) | `crisp key-pose hold (tame) snapping into high-velocity strike (tsume)` | Fixes uniform "slow-motion Tai Chi" sword swings |
| 3 | `金田系白黒衝撃コマ` (Kanada Flash) | `2-frame high-contrast monochrome Kanada impact flash on blade collision` | Adds authentic theatrical hit-stop punch |
| 4 | `オバケ` (Obake Smears) | `hand-drawn 2D obake motion smear frames along the katana arc` | Replaces blurry 3D motion blur with cel ink smears |
| 5 | `セル影一段` (1-Shadow Cel) | `strict flat 2-tone cel shading, hard-edge 1-shadow boundary, zero airbrush` | Stops mid-shot drift from 2D cel art into 3D plastic |
| 6 | `つけPAN` (Tsuke-Pan) | `locked-character tsuke-pan camera whip with diagonal speed-line background` | Keeps hero face razor-sharp during extreme dashes |
| 7 | `回り込み作画` (Mawarikomi) | `hand-drawn background rotation (mawarikomi) parallax around subject` | Dynamic 180-degree hero orbit without CGI stiffness |
| 8 | `口パク` (Quoted Lip-Sync) | `single-speaker medium close-up, lip-flap synced to: "Exact spoken line"` | Prevents wrong speaker or off-beat mouth flapping |
| 9 | `マルチプレーン撮影` (Multi-Plane) | `subtle multi-plane cel camera parallax between foreground rain and backdrop` | Separates flat painted background layers with depth |
| 10 | `撮影処理・透過光` (Satsuei Glow) | `post-compositing satsuei diffusion glow, subtle halation on blade edge` | Adds finished Ufotable/MAPPA theatrical photography glow |

## Reference 52K JSON Director Template (`continuity_locks.headcount`)

```json
{
  "style_bible": "1990s theatrical 2D cel anime, 12fps on-twos timing, crisp black ink lineart, 1-shadow flat cel shading, satsuei halation bloom, zero 3D CGI",
  "continuity_locks": {
    "headcount": 2,
    "spatial_axis": "Silver-haired swordswoman locked screen-left; crimson-armored rival locked screen-right"
  },
  "timeline": [
    { "t": "00.0s-05.0s", "cam": "low-angle 35mm hold", "action": "Tame stillness in heavy rain; thumb clicks katana guard open 2cm." },
    { "t": "05.0s-10.0s", "cam": "tsuke-pan whip right", "action": "Explosive tsume dash with obake smear frames; 2-frame monochrome Kanada impact flash." },
    { "t": "10.0s-15.0s", "cam": "180-degree mawarikomi orbit", "action": "At 12.0s azure seal ignites; cloak transforms plate-by-plate into white valkyrie armor." },
    { "t": "15.0s-20.0s", "cam": "medium close-up", "action": "Rain steams off blade; she speaks in Japanese: \"この一太刀で、夜を断つ！\"" }
  ]
}
```
