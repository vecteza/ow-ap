# OpenWood social kit

Everything the weekly posting task needs. Posters are 1080x1350 PNG/JPG feed images; Reels are 1080x1920 MP4.

## Brand
- Colours: ink #141110 · cream #f4efe8 · red #d6332a · mute #6b625b
- Font: Plus Jakarta Sans (`jak.woff2`, weights 200–800). Headlines 800, tight letter-spacing (-.04em).
- Logo: `logo.svg` (recolour the fill: ink on light, white on dark).
- Layout reference: posters 25–28 (`gen_2026-12-28.py`), see "Poster style" below. `gen.py` and the older `gen_*.py` files are the previous style: use them only for code helpers and for the review-post collage.

## Poster style (from Usman, 23 Dec 2026)
Approved references, look at all four before designing:
`posters/2026-12/25-ready-in-30-laptop-table-xl.jpg`, `posters/2026-12/26-new-year-harmony-desk.jpg`, `posters/2027-01/27-chai-homework-round-coffee-table.jpg`, `posters/2027-01/28-upstairs-2-tier-book-shelf.jpg`.

- **One idea per poster.** Start from a short line that is true of that product only (30 seconds to set up; chai at 5, homework at 6; your desk has an upstairs). Then pick the layout that shows that idea.
- **A different layout for every post.** No two posters in a week share a layout, and don't repeat a layout from the last ~4 weeks. Do not copy 25–28 with the product swapped: match their quality and simplicity, not their arrangement.
- **Vary the background** across the week: brand red, cream, ink, a full-bleed photo, or a deep colour taken from the product photo.
- **Few words, very large type.** One headline, the product name, one short fact line (sizes or colours), logo and openwood.pk. No feature lists, icon rows, pills, cards or badges; benefits go in the caption.
- **The product is the hero:** large, real gallery photo or a clean cut-out of it (save cut-outs in `kit/cut/`). Let the type and product interact (overlap, sit behind, point at a part) when it helps the idea. Never redraw or alter the product itself.
- **Facts must be true** in the live product data (sizes, colours, setup, sold count).
- **Check at full size:** clean cut-out edges, no cropped faces, no text touching the product or the poster edge, no headline breaking mid-word, no other brand's logo visible.
- Review posts keep the customer-photo collage rule below, but with the same large type and low clutter.

## Rules (from Usman)
- Materials: white/black panels are laminated MDF with smooth brown wood-grain edge banding, never layered plywood edges. Describe them that way in prompts and captions. Metal parts are textured black (or white) powder coat.
- No prices on posters by default. Use social proof ("1,200+ sold"), benefits, "openwood.pk". Prices only when the price itself is the hook (e.g. "Desk upgrades under Rs 3,000"); then check them against the live store.
- Videos/Reels: no watermark overlay; put a ~3 s OpenWood end splash (`reel/splash-template.html`) at the end, with a 0.5 s crossfade and the audio fading out.
- Reels get a 1080x1920 cover (`reel/cover-template.html`); keep text inside the middle 1080x1350 (grid crop).
- Captions: short hook, 2–4 benefit lines, "🛒 openwood.pk", Cash on Delivery line when useful, 6–9 hashtags incl. #openwood. No prices unless it's a price-hook post.
- Assembly visuals: show the golden threaded screw inserts where screws go into wood.
- Never use copyrighted characters/brands in designs.
- **Review posts (from Usman, 15 Nov 2026):** always show the customer's own uploaded photos as a collage of tiles laid over the main product image (see poster 08 in `gen_2026-11-16.py`, `.cp` styles). Photos are in `reviews/<product-slug>/<author>-NN.jpg` (index: `reviews/reviews.json`, refreshed by the same workflow). Prefer reviews that have photos; use only the quoted reviewer's photos; Read each photo first and crop out anything unsuitable (faces, address labels, copyrighted characters on screens). If the reviewer uploaded no photos, pick another review that has them where possible.
- **Different image every time (from Usman, 15 Nov 2026):** every poster must use a product gallery image that has never been used before (check `posting-log.md`), and no two posters in the same week may share an image. This applies to review posts' main image too.

## Publishing pipeline
1. Render posters to `posters/YYYY-MM/` (JPG, quality ~80).
2. `git push` to main, then use the commit-pinned raw URL:
   `https://raw.githubusercontent.com/vecteza/ow-ap/<commit>/posters/YYYY-MM/<file>.jpg`
3. `social_media_upload(url=…)` → `image_id` (videos return `type: video`).
4. `social_post_create(caption, image_id, networks=["instagram","facebook"], publish_at="YYYY-MM-DD 20:30")`.
   Reels: `type="reel", video_id=…, cover_id=…`; optional `collaborators="username"` (Instagram only).

## Product photos
- `products/` is refreshed from openwood.pk by the GitHub workflow `Fetch product images` (Saturdays 12:00 PKT, before the posting task). `products/products.json` lists every product (id, name, slug, url, categories, short_description, images). Each product folder holds ALL its gallery images (`01.jpg`, `02.jpg`, …; 01 is the main photo).
- The workspace can't reach openwood.pk directly; to refresh mid-week, edit `kit/refresh.txt` and push — the workflow runs on that push.
- `img/` holds extra hand-picked photos.
- **Rotate gallery images:** every product has several photos. Never reuse an image file already listed in `posting-log.md`; pick the next unused one in that product's folder (lifestyle/in-room shots first, then detail shots). Only reuse once all images of that product have been used.

## Log
`posting-log.md` lists every post scheduled, with the source image file(s) used, so products, angles and images rotate.
