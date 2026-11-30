# Public release checks — 2026-11-30

- New repository with new history; original private repository remains private.
- Private 837-file archive replaced with a 37-file fictional example archive.
- No original family portraits, flight times, origin city, personal budget, booking documents, venue photos or private filesystem paths included.
- Dates changed to fictional 2030 sample. Airport illustrations containing old travel details replaced by neutral SVG route diagrams.
- AI-generated maps/fictional characters retained; third-party library/font notices included.
- Archive checksums and all demo references/hotspots pass. Planner: 13 tests pass.
- Browser: 8 dates and place cards open; desktop/mobile rendered; mobile has no horizontal overflow; no page JavaScript errors. Map tiles loaded in the test.
- Screenshots captured from public example, not copied from private version.
- Scanner false positives reviewed: /home/ inside a public hotel URL is not a filesystem path; validator's denylist contains blocked-name literals by design. Filesystem scan now excludes URL text only for that rule.

## Limits

This remains an eight-day example, not an arbitrary itinerary importer. No cloud message backend, real-time routing/GPS, complete destination guide or booking validation is claimed. Demo landmarks and external links must be rechecked. No hosted website is deployed by publishing this repository. Image rights and publication review are not guaranteed by an automated scanner alone.
