# Chalet Le Grand Fromage & Studio, Valberg

Bilingual (EN/FR) multi-page website for lgfchalets.co.uk. Plain HTML, CSS and JS: no build step is needed to host it.

Pages: Home, The Chalet (Chalet with bedrooms, Studio), Rates, Availability, Practical info (Getting there, Valberg, FAQ), Contact.

- Upload the whole folder (index.html, the other pages, `assets/`, `sitemap.xml`, `robots.txt`) to any web host.
- Photos currently load from the old site's server. Once downloaded they will be bundled in `images/`.
- Availability calendar: replace `YOUR_CALENDAR_ID` in `availability.html` with the public Google Calendar ID.
- `_source/build.py` regenerates all pages (`python3 build.py`); edit copy there rather than in each page.
