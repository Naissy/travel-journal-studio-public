# Hotel comparison

Choose the neighborhood using actual stations, day trips, evening food, luggage and walking limits. “Near Namba” is not near every Namba station: name line and entrance.

Compare three specific room configurations, with value/convenience/space as angles rather than unverified claims of cheapest or best. Include:
- Exact room name, official URL, checked date, floor area, beds/extra beds, occupancy and room count.
- Same dates, guests, currency and price basis for quotes; taxes, breakfast and cancellation terms.
- Named station/exit and credible walking access; elevators/accessibility only if verified.
- A reason to choose it and a concrete compromise.

Without a live quote: `price.amount = null`, `status = "unverified"`; display “待查指定日期房价 / 房态未核实”. Never reuse a search snippet's “from” price for future dates. A source check is not an availability check.

Choosing a candidate sets its status to selected, not booked. Only the user's booking evidence establishes a fixed anchor. Do not alter it without their instruction. Verify each room's occupancy, not a property's overall capacity.

A hotel change affects future map start/end, transfers, timing and walking. Recompute when routing data exists, otherwise invalidate dependent estimates. Never leave a stale “12-minute walk” after changing hotels.
