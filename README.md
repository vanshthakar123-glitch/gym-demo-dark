# THE GYM CLUB — dark fitness website concept

A standalone, responsive eight-page website demo by Studio Plain Theory for Project 50K. The generic concept identity deliberately avoids references to real gym locations, contact numbers, customers, testimonials or bookings.

## Pages

- **Home** (`index.html`): cinematic hero, animated training strip, program and coach introductions, facilities and membership highlights.
- **Training** (`training.html`): program category filtering, seven-day interactive sample timetable and preselected trial links.
- **Coaches** (`coaches.html`): illustrative trainer profiles and a sample personal-coaching process.
- **Facilities** (`facilities.html`): strength, cardio, performance and movement zones.
- **Membership** (`membership.html`): monthly and annual-equivalent sample rates, plan comparison table and FAQs.
- **Gallery** (`gallery.html`): category filters and keyboard-operable image lightbox.
- **About** (`about.html`): club concept and philosophy.
- **Plan a trial** (`trial.html`): a local-only, validated preview of a trial enquiry. The page sends and stores nothing.

## Run locally

No build or dependencies are needed for serving the site. From this directory, run:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000/ and follow the site navigation. The generated HTML files are the ready-to-host site. To regenerate the shared header/footer/page content after editing, use `python3 scripts/build.py`.

## Hosting

Deploy the repository root as a regular static website, without an install or build command. Clean URLs are not required; all routes are standard HTML files. The site works on ordinary static hosting, including Netlify and Vercel. Respect hosting-provider terms, plan limits and commercial-use rules; this repository doesn't create or subscribe to any paid service.

## Demo and privacy

All facilities, schedules, rates, coach profiles and imagery are for illustration only. They do not represent a real gym. The sample trial form prevents submission, makes no network request, persists no data, and stays disabled if JavaScript is unavailable. No analytics, payment processor, cookies, backend or remote JavaScript is used. Visitors should enter fictional sample details only.

## Assets

All gym and people imagery is original AI-generated concept imagery created for this design (locally optimized as WebP). Barlow Condensed, DM Sans and DM Mono are locally bundled open fonts under SIL Open Font License 1.1; see the corresponding license files in `assets/fonts`. No brand-owned third-party media or hosted fonts are fetched.

## QA

Run the dependency-free interaction-logic test with `node scripts/logic-test.cjs`.

Optional browser flow test: `node scripts/qa.cjs` with Playwright and Chromium installed (set `CHROME_BIN` to your Chromium binary if needed). The script exercises all eight routes at four viewport widths, the timetable/category filter, trial prefill and local preview, pricing toggle, FAQ, gallery controls, mobile navigation and the disabled no-JavaScript form.
