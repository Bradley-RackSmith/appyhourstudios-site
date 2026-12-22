# appyhourstudios.com

This repo **is** the Appy Hour Studios website: the studio home page and each app's pages.
GitHub Pages serves `main` at appyhourstudios.com, so **a push to `main` is live within a
minute or two**. All website work happens here; the app projects don't keep copies.

**This repo is public, and every file in it is served on the site (this one too).** Never put
anything private here: personal email addresses, keys, tokens, unreleased plans.

## Layout

| Path | What it is |
| --- | --- |
| `index.html`, `studio.css`, `assets/` | The studio home page and its logo, icons, link-preview image and card banners (`assets/cards/`) |
| `favicon.ico`, `site.webmanifest`, `404.html`, `CNAME`, `.nojekyll`, `robots.txt`, `sitemap.xml` | Site-wide files (`CNAME` holds the domain: don't change it) |
| `app-ads.txt` | AdMob's authorised-seller line for the games (publisher pub-6074507773310432). Google crawls it from the developer website in each App Store listing: keep it at the site root, unchanged unless AdMob says so. |
| `news/` | The studio's News page (`index.html`, newest first, each post an `<article class="post" id="…">`) and its Atom feed `feed.xml`. On every launch or notable update: add a post (only what's on the App Store, never plans), regenerate `feed.xml` with `python3 news/make-feed.py`, update the three **Latest news** cards on the studio home, and the sitemap's `<lastmod>` |
| `reroute/` | ReRoute Racing: home, support, privacy, press kit, `assets/` (`shots/`, `press/` and `hero.mp4` come from the game's `web.ps1`; `hero-phone.mp4` is a 960-wide copy of `hero.mp4` for phones (ffmpeg, CRF 30): remake it when `hero.mp4` changes; the trailer's cover, `preview-cover.jpg`, is a clean capture from `store/raw/` (the `preview.jpg` that `web.ps1` writes has a caption burned in: don't use it); `screens/` are clean captures from its `store/raw/`, captioned on the page) |
| `reroute/remote-settings.json` | **Read by the live ReRoute app at launch** (map services on, slow or off; busy message). A broken file affects every player: keep it valid JSON and change it only on purpose. |
| `racksmith/` | RackSmith Fitness: home, support, privacy, press kit (`press.html`, files in `press/`) |
| `racksmith/fonts/` | Teko (headings) and Inter (text), Latin sets from Google Fonts, with their `OFL-*.txt` licences: keep them together |
| `racksmith/site.js` | `LIVE` (the version on the App Store), `APP_LIVE`, `APP_URL`; items tagged `data-v`, `data-only`, `data-until` show or hide by version |
| `skyfill/` | Skyfill Squares: home, support, privacy, press kit (`press.html`; `press/` holds the App Store screenshots as JPEG, header art, 1024 icon, trailer and `thumb-*.webp` previews, made from the game's `docs/store/`), `assets/` (icon, screenshots and link preview made from the game's store frames in `~/dev/skyfill-squares/docs/store/`) |
| `ricoshot/` | Ricoshot: Slime Siege: home, support, privacy, press kit (`press.html`; `press/` holds the App Store screenshots as JPEG, header art, 1024 icon, trailer and `thumb-*.webp` previews, made from the game's `docs/store/`), `assets/` (icon from `~/dev/ricoshot`, screenshots captured from the simulator, link preview drawn to match) |
| `honeyspell/` | Honeyspell: Word Hive Puzzle: home, support, privacy, `assets/` (icon, screenshots from the raw simulator shots in `~/dev/honeyspell/build/raw`, link preview cut from `docs/store/header-and-search/`) |
| `spellbrew/` | Spellbrew: Word Sort Puzzle: home, support, privacy, press kit (`press.html`; `press/` holds the App Store screenshots as JPEG, header art, 1024 icon, trailer and `thumb-*.webp` previews, made from the game's `docs/store/`), `assets/` (icon and favicon from `~/dev/spellbrew`'s app icon, link preview drawn from it; screenshots are web copies of the App Store frames in `~/dev/spellbrew/docs/store/`). AdMob ads, so its privacy policy follows Honeyspell's. Its home page follows Skyfill's layout (daily section, how-it-plays cards, a themed list, Made for everyone, FAQ). App Store Apple ID 6841701589. |
| `beeplings/` | Beeplings: Robot Learning (kids' learning game, ages 2-6; App Store Apple ID 6838445293): home, support, privacy, `assets/` (icon and favicon from `~/dev/beeplings`; screenshots captured from the simulator with its debug launch arguments, link preview drawn from three of them). Its privacy policy is the Kids-category one: no data collected, no ads. |
| `furlockhounds/` | Furlock Hounds: Pup Detective (cozy puppy-detective mystery game; App Store Apple ID 6846087427): home, support, privacy, `assets/` (icon and favicon from `~/dev/snoutlock`'s app icon; `shot-*.webp` are web copies of the App Store frames in `~/dev/snoutlock/docs/store/`, `screen-*.webp` of the raw captures in its `build/raw/`; link preview drawn from the icon on the icon's violet sky with its scent trails). AdMob ads, Game Center and reminders, so its privacy policy follows Spellbrew's; home page in Spellbrew's layout. The app links to `furlockhounds/support.html` and `furlockhounds/privacy.html` (AdMob has the privacy address too): keep those paths. |

App icons on pages are WebP copies of each app's `icon.png`: `icon-112.webp` (top bar, studio cards) and `icon-256.webp`
(hero, closing band). Remake them when an icon changes; `icon.png` stays for the press kit and apple-touch-icon.

Each app's pages keep their own look, inside one shared frame:

- **Top bar** (`.top` in each app's `style.css`): the studio's aurora colours over navy with the tile
  strip beneath. It opens with `.crumbs`: the studio's hourglass mark on a light tile
  (`../assets/appy-hour-mark-72.webp`, linking to the studio home), a divider, then the app's icon and
  name (linking to the app's home), the name set in the studio's Fredoka SemiBold (the `.crumbs .brand` rule at the end of each app's `style.css`), except RackSmith, which keeps its own Teko. The top nav is the **same on every page of an app**: the home
  page's sections (as `./#…` on other pages) and **Support**, with `aria-current="page"` on the page you're on. Live games end the nav with a **Get the app** button (`a.nav-cta`, the app's accent colour, linking to its App Store page; just "Get" on phones): add it on release day.
- **Footer:** `© 2026 Appy Hour Studios, LLC` (linking to the studio home), then **Home · Support ·
  Privacy** (· **Press** where there's a press kit).
- **Titles:** `<App name>: <what it is> for iPhone` on the home page (under 60 characters, the words people search for: "Word Sort Puzzle", "Star-Block Puzzle"), then `Support · <App>`, `Privacy Policy · <App>`, `Press kit · <App>`.
- **Support pages** open with the support address and what to include (iPhone model, and what
  happened). **Privacy pages** show `Last updated: <date>.` under the heading.
- **Studio home:** apps are grouped under **Games** and **Fitness**, two cards across on wide screens
  (live apps first, then Coming soon; a lone card spans the row). Each card has a banner from
  `assets/cards/<app>.webp` (640×336, drawn at 2× to one template: the app's own colours with three of its
  real screens in phone frames fanned out, no text, since the card names the app; ReRoute, a landscape game,
  has three sideways phones over its racing red with a checkered strip), the app's short name (Ricoshot, not "Ricoshot: Slime Siege"),
  a status tag
  (`.status.live` "On the App Store" or `.status.soon` "Coming soon"), and on live apps an "App Store ↗"
  link. On release day: switch the tag, add the App Store link, and move the card up with the live ones; on the app's
  home page add the `apple-itunes-app` meta tag, and `"offers"` (price 0) and `"installUrl"` to its structured data.
  Below the cards: **Latest news** (the three newest posts from `news/`), then **About the studio** (the promises every app keeps: free to download, no account,
  progress on your phone, no analytics; keep them true for every new app), then **Contact** (links to
  each app's Support page, and bw@appyhourstudios.com for business and press).
- A new app copies this frame: the `.crumbs` CSS block at the end of any app's `style.css`, the header, the footer.
- **Game home pages share one layout** (Skyfill's is the model): the hero; four screenshots with the rest
  behind "More screenshots" (`.gallery`, `details.more-shots`); centred section headings (`.intro`);
  feature spotlights (`.spot`, `.spot.flip`: a real screen from the game in a CSS phone frame,
  `assets/screen-*.webp` 600×1304, beside its kicker, heading, text and `ul.points`); smaller features as
  light lists (`.features`, three across, no boxes; keep rows even: 3 or 6 items); questions centred
  with a +/– marker; then the closing download band (`.get`). The CSS lives at the end of each app's
  `style.css`, adapted to its colours.
- **Support pages** follow RackSmith's: a "Support" label, "How can we help?", the support address in a
  card (its link pre-fills the subject "<App> support"), then questions grouped under small labels,
  each opening to its answer.

The studio page takes its colours from the logo art
(tokens at the top of `studio.css`: the tiles' cyan, blue, orange and coral, navy text). The logo
and name sit on a dark navy "aurora" band (`.band`, on the home and 404 pages) over a near-white page.

## Conventions

- **Addresses are lowercase** (`/reroute/support.html`); `404.html` redirects mixed-case ones.
- **Copyright:** "© 2026 Appy Hour Studios, LLC". The LLC is named as developer in the press kit and privacy policies.
- **App Store buttons:** Apple's official white "Download on the App Store" badge, an unchanged copy
  of the SVG from Apple's marketing tools (`toolbox.marketingtools.apple.com`), served from
  `assets/app-store-badge.svg` (`../assets/app-store-badge.svg` on app pages). Apple's rules: don't
  recolour, restyle or edit it, at least 40px tall, one per layout area.
- **No analytics, trackers or third-party scripts, and nothing loaded from other servers.** Fonts,
  the badge and images are all served from this site (RackSmith's Teko and Inter are in
  `racksmith/fonts/` with their licences). The privacy policies promise none.
- **Support addresses:** `reroute.support@appyhourstudios.com`, `racksmith.support@appyhourstudios.com`, `skyfill.support@appyhourstudios.com`, `ricoshot.support@appyhourstudios.com`, `honeyspell.support@appyhourstudios.com`, `beeplings.support@appyhourstudios.com`, `spellbrew.support@appyhourstudios.com`, `furlockhounds.support@appyhourstudios.com`.
- **When a stylesheet or script changes**, bump its `?v=` in the pages that load it (RackSmith
  uses `style.css?v=…` and `site.js?v=…`), or visitors keep the old cached copy.
- **Privacy policies:** change the "Last updated" date whenever the wording changes.
- **Images:** WebP where possible, sized for how they're shown, with `width`/`height` and alt text.
- **Check every change at phone width** (375px) as well as desktop, with no sideways scrolling.
- **Contrast:** all text meets WCAG AA against what's behind it (4.5:1, or 3:1 for large text). Kickers and small
  labels in an app's accent colour are the usual risk: use a deeper or lighter shade of it for text if needed.
- **Email addresses** in links have `<wbr>` before the `@`, so on phones they wrap there, not mid-word.

## Search (SEO)

- Every page's `<head>` has, after the description: `<link rel="canonical">` (its full https address, `/<app>/`
  for home pages), `og:` tags (type, site_name, title, description, url, a 1200×630 image) and `twitter:card`.
  Support, privacy and press pages share their app's `og-image.jpg`.
- Each app's home page has a `MobileApplication` block of structured data (`application/ld+json`): name, url,
  description, image, iOS version, category, publisher, four `screenshot`s from the gallery, and for live apps a
  free `Offer`, the App Store `installUrl` and `sameAs`. Every app page also has a `BreadcrumbList`
  (Appy Hour Studios › App › Page). The studio home has the `Organization` (founder, Orlando) and `WebSite`.
  Keep the facts in step with the page (iOS version, price). Never add ratings or reviews that aren't real:
  Google's Rich Results Test passes without them, flagging only the optional `aggregateRating`.
- `sitemap.xml` lists every page (not `404.html`, which is `noindex`): add new pages to it, and update a
  page's `<lastmod>` when its content changes. `robots.txt` points to it.

## Preview, publish, check

1. `git pull` first: the site is edited from more than one computer.
2. Preview: `python3 -m http.server 8766` here, then open http://localhost:8766 (on Windows: `python`).
3. Commit, then push to `main` **only with the owner's go-ahead**: pushing is publishing.
4. Check the deploy:
   ```bash
   gh api repos/Bradley-RackSmith/appyhourstudios-site/pages/builds/latest --jq '.status + " " + .commit[0:7]'
   ```
   Then fetch the changed page from https://appyhourstudios.com with `?x=<random>` to skip caches.

## What comes from the app projects

- **ReRoute Racing** store media: the `reroute-racing` repo's `scripts/store/web.ps1` writes
  web copies of the screenshots and videos into `reroute/assets/` here. It finds this repo next to
  it (`../appyhourstudios-site`), or wherever `SITE_REPO` points.
- **RackSmith** screenshots and icons come from the RackSmith project; copy them into `racksmith/`.
  The press kit's downloads in `racksmith/press/` are the 2.0 store set (`store-assets/app-store-2.0-6.9in/`,
  `header-and-search-2.0/header-21x9-3840x1646.png`; the Watch shots are still 1.4's `app-store-1.4-watch/`),
  with `thumb-*.webp` previews made from them. The 2.0 home page's `v2-*.webp` screens came from the app
  session's simulator captures (`store-assets/raw-2.0/`). Refresh them when a release brings new screenshots.
- App facts (features, prices, versions, what's free) come from each app's own project: check
  there, or ask, before changing claims on a page.

## Logo

The studio art is the hourglass inside a phone, with app icons in its glass streaming up and out
of the screen (December 2026, made with an image generator from a brief, then cut out by hand).
`assets/appy-hour-mark.webp` (640 wide) and `-480.webp` are it on a transparent background, shown
at 268px wide (200px on phones) with a faint blue CSS glow; `-72.webp` is the copy for the apps'
top bars. The name next to it is real text, set in Fredoka (Bold for "Appy Hour", SemiBold for "STUDIOS"), served from `assets/fonts/` with its licence (`OFL-Fredoka.txt`, keep it with the fonts); the same files as Beeplings uses. The favicons are the top bulb and glowing neck on
navy; `apple-touch-icon.png`, `icon-192/512.png` are the whole art on navy; `og-image.jpg` is
the art and the name on the navy aurora. The source is 914×1363: big enough for the web, not for
print. A larger export from the image tool is needed for print or a big press image.
