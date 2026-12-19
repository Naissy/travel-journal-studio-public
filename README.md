# Travel Journal Studio · AI trip planning and interactive travel journals

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Español](README.es.md)

**Travel Journal Studio** is an open-source skill for Codex and other AI assistants that support local skills. Turn a trip idea, itinerary or travel PDF into an illustrated travel journal website for desktop and mobile.

Open a two-page spread at home. On the train, tap today's map to see the next stop, the lunch options nearby and the rest of the day.

[Install the skill in Codex](#install) · [Try the demo locally with Python 3](#demo) · [FAQ](#faq)

## Preview the eight-day Kansai itinerary

![Kyoto journal spread with an illustrated route and date tabs](docs/screenshots/kansai-desktop.webp)

The screenshots show a fictional trip through Japan’s Kansai region from January 3 to 10, 2030. The sample site is in Chinese. Select a date to explore the timeline, food suggestions and estimated steps. Tap a place for details or switch to the street map.

<img src="docs/screenshots/kansai-mobile.webp" width="320" alt="Osaka day view with a tappable map and date navigation" />

<a id="install"></a>
## Install the skill in Codex

For a first install, use Git and restart your client. If the folder exists, check local changes before updating.

```bash
git clone https://github.com/Naissy/travel-journal-studio-public.git ~/.codex/skills/travel-journal-studio
```

### Plan a trip from a PDF or a rough idea

> $travel-journal-studio Build a mobile-friendly travel journal for Kyoto and Osaka, April 5–9, 2027, for two friends. We like gardens and small cafés. Keep the reservations in my attached itinerary fixed. Flag conflicts and show one day with an illustrated map and clickable place cards before building the rest.

<a id="demo"></a>
## Try the demo locally with Python 3

Run these commands from the cloned repository root. They rebuild the included example. Start a conversation with the skill to create your own itinerary.

```bash
cd ~/.codex/skills/travel-journal-studio
python3 example/studio/build.py
python3 -m http.server 8000 --directory example/site
```

[http://localhost:8000](http://localhost:8000) · Open the local preview. Map tiles and fresh exchange rates require internet access. The pocket guide contains sample entries.

## What can I customize?

- **Daily routes and pace** — Ask for a plan only, or a full website. Specify departure and return times. The default day runs from 09:00 to 20:00 local time, including dinner and the ride back. To revise one booking, ask the assistant to update the affected timeline, map pins and cards together.
- **[Pixel companions](references/traveler-profiles.md)** — Choose an original avatar, a custom likeness or no character. An optional eight-question quiz turns your answers into a travel preference chart. Photos are optional.
- **[Destination guide](references/destination-pocket.md)** — Request local transport, payment tips, etiquette and phrases with dated sources. The workflow covers multiple countries and currencies. Each new site needs its own research and checks.

## FAQ

### Can I use the map for navigation?

The demo uses Leaflet and OpenStreetMap. Dotted lines show visit order. Use a navigation app for live GPS or transit directions.

![Geographic map with hotel and sightseeing markers](docs/screenshots/gps-map.webp)

### Can I use this outside Japan?

Yes. Ask for local sources and currencies for each destination. The sample JPY/CNY converter shows a dated reference rate.

<img src="docs/screenshots/pocket-guide.webp" width="650" alt="Searchable Japan pocket guide and yen converter" />

### Does it book travel or publish my site?

Bookings stay separate. The assistant prepares editable files and checks the pages. Publishing requires your approval. Remove private details from any itinerary you share publicly.

## Developer resources and licensing

[SKILL.md](SKILL.md) · [Workflow](references/workflow.md) · [Data contract](references/data-contract.md) · [Performance](references/loading-performance.md) · [Maintenance](references/maintenance.md) · [Contributing](CONTRIBUTING.md)

Original code and documentation use the [MIT](LICENSE) license. Demo illustrations and fictional characters are generated. See the third-party notices for fonts and map services. [THIRD_PARTY.md](THIRD_PARTY.md)
