# Good As NZ - daily posting guide

Instagram: @goodasnz (name "Good As NZ"), connected to Metricool brand "Kiwi Shopfront" (blogId 8639936), Instagram slot only.
Do NOT post to the Facebook page on that brand. Providers must be Instagram only.

## What the page is
New Zealand good news, focused on **New Zealanders doing amazing things and good deeds**:
local heroes, kindness, volunteers, rescues, community efforts, young people doing cool stuff.
Nature / stats stories (conservation, records) are allowed only occasionally: at most 1 in every 5 posts.

## Story rules
- New Zealand only, real named people or groups where possible.
- Recent: ideally the last 2 weeks, never older than about 2 months.
- Every fact comes from a page you actually opened (WebFetch), from a reputable NZ source
  (RNZ, 1News, NZ Herald, Stuff, ODT, The Spinoff, Police, DOC, local papers, councils, charities).
- Not already posted: check `goodasnz/log.csv` and skip any story already there.
- Skip: politics, crime-led stories, deaths or tragedy, anything involving harm to children,
  health/medical stories, anything divisive. Rescue stories are fine; add a short safety line
  in the caption (e.g. stay where your feet can touch, call 111).
- Quotes: copy exactly from the source, keep under 15 words, one quote per source.
- Never use photos from news sites. Posts are text designs made with tools/render.py.

## Making the images
1. `pip install --break-system-packages -q cairocffi pillow`
2. Write a JSON spec, then `python3 goodasnz/tools/render.py spec.json out.png`
   - People story: {"kind":"people","scheme":"green"|"yellow","tag":"LOCAL HERO"|"KINDNESS"|"COMMUNITY"|...,
     "headline": "...", "body": "2-4 sentences", "quote": "exact quote", "who": "Name, short description",
     "source": "Outlet, D Mon YYYY"}
   - Stat/nature story: {"kind":"stat","scheme":...,"tag":...,"hero":"90","hero_note":"...",
     "headline":"...","body":"...","source":"..."}
   - Headline: short and punchy, under ~45 characters. Body: under ~45 words.
3. Alternate the scheme: look at the last line of log.csv and use the other colour.
4. Look at the rendered image (Read it) and fix anything that overflows or looks off.
5. Convert to JPEG: `python3 -c "from PIL import Image; Image.open('out.png').convert('RGB').save('out.jpg', quality=90)"`
6. Save to `goodasnz/YYYY-MM/YYYY-MM-DD-slug.jpg`, append a row to log.csv, commit and push to main.
7. Image URL for Metricool: https://raw.githubusercontent.com/ZaneMarsh71/zane-media/main/goodasnz/YYYY-MM/FILE.jpg
   (check it returns 200 with curl -sI before scheduling).

## Caption format
Line 1: hook + one emoji. Blank line. 2-3 short paragraphs telling the story in plain Kiwi English.
Optional exact quote on its own line. Optional "how to help" line if there's a real way to help.
Then: "Source: Outlet, D Month YYYY" (and site domain). Then 6-7 hashtags, always starting
#goodasnz #goodnews #newzealand #aotearoa.

## Scheduling (Metricool)
createScheduledPost, blogId 8639936, providers [{"network":"instagram"}], instagramData {"type":"POST"},
autoPublish true, timezone Pacific/Auckland. Two posts a day: 12:00 and 18:30 NZ time.
