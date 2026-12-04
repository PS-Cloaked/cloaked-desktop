# Reskin HTML prototype — build spec for page parts

Goal: rebuild the Figma "Cloaked desktop · Reskin" prototype (Figma file `Sq0rZegrRxUs7cweeeukK0`, page `1179:48707` "Reskin",
section `637:19637`) as real HTML/CSS/JS — semantic markup, real text, not screenshots. Visual target = the Figma frames, 1:1
at 1512 × 982. The shell (browser bar + sidebar + page switching) is DONE; you build one or more page **parts**.

## Files
- Shell (do NOT edit): `/home/claude/ce/reskin/reskin.src.html`
- Your part(s): `/home/claude/ce/reskin/parts/<part>.html` (one file per part name given to you)
- Your assets: `/home/claude/ce/assets/reskin/<part>/…` (reference them as `assets/reskin/<part>/file.svg` — paths are relative to `/home/claude/ce/`)
- Build: `python3 /home/claude/ce/reskin/build.py` → writes `/home/claude/ce/reskin.html` (other agents build too; that's fine)
- Preview server is already running: `http://localhost:8765/reskin.html#<page>` (serves `/home/claude/ce/`). If it's down: `cd /home/claude/ce && python3 -m http.server 8765` in the background.
- Screenshot helper: `node /home/claude/test/rs.js 'reskin.html#<page>' /tmp/<out>.png "<optional JS to run first, e.g. RS.collapse(true)>"` (1512 × 982). Playwright is preinstalled (`require('playwright')` works from /home/claude/test).
- Never edit other parts, the shell, or anything outside your part file + your asset folder. Never touch `/home/claude/ce/home.html`, `index.html`. If the shell needs a change, say so in your report.

## Part file format
One file holds, in any order:
```html
<style> /* every selector scoped under .pg[data-pg="<page>"] (or your overlay's id) */ </style>
<section class="pg" data-pg="<page>"> … markup … </section>
<script> (function () { … })(); </script>
```
- A page is `<section class="pg" data-pg="…">`. It fills the main area right of the sidebar (`position:absolute; inset:0; overflow-y:auto`) — the page scrolls inside it.
- Full-screen pages that sit over the sidebar (Cloaked Pay, Paywall) add class `ov` (fixed under the 84px browser bar, above the sidebar).
- Register: `RS.hooks['<page>'] = { enter: function (state) {…}, leave: function () {…} };` and `RS.code['<page>'] = ['CODE', 'Figma <frame id>'];`

## Shell API (global `RS`)
- `RS.go(page, state?)` — switch page (DISSOLVE .2s ease-out, updates the URL bar + sidebar highlight). Pages: `home`, `data-removal`, `identities`, `inbox`, `pay`, `account`, `subscription`, `paywall`.
- `RS.back()` · `RS.collapse(true|false|undefined=toggle)` · `RS.collapsed()` · `RS.page()`
- Any element with `data-go="<page>"` (optional `data-state='{"…":…}'`) navigates on click.
- Sidebar collapse: `html.sb-c` is set when collapsed; the sidebar animates 372 → 81px over .4s ease-in-out and the main area widens. **Your layout must be fluid**: Figma's content frame is 1140 wide expanded / 1431 collapsed — use the same paddings/gaps, let widths flex (grids/columns that grow), never fix the page width to 1140.

## Tokens (defined on :root by the shell — use them; don't hard-code colors that have a token)
`--bkgd-01 #F3F1ED` · `--bkgd-02 #FFF` · `--bkgd-dark #1B1B18` · `--text-1 #141410` · `--text-2 #84827E` · `--text-1-dk #F3F1ED` · `--divider rgba(11,11,10,.15)` ·
`--btn-primary #0B0B0A` · `--btn-primary-text #FFF` · `--brand #FF550C` · `--black #0B0B0A` · `--identity-blue-01/02` · fonts `--sans` (SF Pro) / `--serif` (New York → Simula) · easing `--ease-io`, `--ease-out`.
If Figma uses a color variable that has no token here, declare it ONCE at the top of your style block as a role-named custom property on your page selector, e.g. `.pg[data-pg="home"] { --data-name: #00C876; }` (name it after the Figma variable, e.g. `data-types/green-name` → `--data-green-name`), then use the var.
Type: Figma text styles → Desktop/Body 16/1.5 −0.16px · Body Small 14/1.2 −0.28px · Desktop/H5 16 Medium(510)/1.4 · Serif/H1 32/1.1 etc. Copy exact sizes/line-heights/letter-spacing from get_design_context.

## Figma access (read-only — NEVER modify the Figma file)
- Load the skills first with the Skill tool: `figma:figma-use` (before any `use_figma`) and `figma:figma-design-to-code` (before any `get_design_context`). Load Figma tool schemas via ToolSearch: `select:mcp__Figma__get_design_context,mcp__Figma__get_screenshot,mcp__Figma__use_figma,mcp__Figma__get_metadata`.
- Session id for every Figma call: `0ab0861c-b150-4228-9758-7b30a68ceb86`; fileKey `Sq0rZegrRxUs7cweeeukK0`.
- In `use_figma`, always first: `const pg = figma.root.children.find(p => p.id === '1179:48707'); await figma.setCurrentPageAsync(pg);`
- `get_design_context` on large frames can be sparse/huge — call it on sub-nodes (rows, cards, sections). Use `get_screenshot` with `enableBase64Response:true` to SEE things (the PNG is also saved to a local file path printed in the result).
- **Assets: figma.com asset URLs are BLOCKED** (curl fails). Export via `use_figma` instead:
  - vectors/icons: `return await node.exportAsync({ format: 'SVG_STRING' })` → write the string to an .svg file (or inline it; for icons that change color, replace the fill with `currentColor`).
  - raster images/photos/logos: `return figma.base64Encode(await node.exportAsync({ format: 'PNG', constraint: { type: 'SCALE', value: 2 } }))` → base64-decode to a .png (export several per call; keep each call's return under ~400 KB, split if needed).
  - Don't export whole screens as images — only real images/icons.
- Prototype interactions: read them with use_figma — `node.reactions` on nodes inside your frames (trigger, action type, destinationId, transition {type, duration, easing, direction}). Translate destinations with the frame map below; replicate the transition type/duration/easing in CSS/JS.

## Frame map (Figma frame → HTML)
| Figma frame | → |
|---|---|
| 597:12816 Proto · Home / 1086:27581 Home · Collapsed | `home` (expanded / `html.sb-c`) |
| 884:37361 Proto · Data Removal / 1086:28886 · Collapsed | `data-removal` |
| 886:38385 Proto · Cloaked Pay | `pay` (overlay, slides up from the bottom: MOVE_IN .6s cubic-bezier(.65,0,.35,1)) |
| 926:32662 All identities (list) / 1043:44928 Grid / 1086:29278 · 1086:29709 Collapsed | `identities` state `{view:'list'|'grid'}` |
| 1145:40927 All identities · Identity panel · 2 open | `identities` with the identity panel open |
| 926:33196 Proto · Inbox / 1086:30032 · Collapsed | `inbox` list |
| 1153:143815, 1153:144173 Proto · Inbox (a message open) | `inbox` state `{msg: …}` |
| 926:33705 Proto · Account | `account` |
| 926:33749 Proto · Subscription | `subscription` |
| 819:59373 Paywall 1 · Choose your plan | `paywall` |
Sidebar rows (Nav item · …) are the shell's — skip them; skip the browser bar.

## Done means
1. Your page(s) render like the Figma frames at 1512 × 982 expanded AND collapsed (screenshot both; compare side by side with the Figma screenshot of the same frame; fix differences in spacing, type, color, icons).
2. Every interaction inside your frames that Figma wires is wired (same transition), plus obvious hover states.
3. `python3 /home/claude/ce/reskin/build.py` runs and the page has no console errors.
4. Report back (final message): what you built, the interactions wired, any Figma inconsistencies, anything you could not match, and any shell change you need. Keep it short.
