# Itinerary rules

Import flights/hotels/reservations as fixed user-provided constraints. Exclude booking codes and images from public output. With unknown flight times, arrival/departure days stay flexible; do not invent airport deadlines.

Begin with two main activities and one optional stop, adjusting to user preferences. Include meals, rests, transfers and buffers. Explain luggage burden when changing hotels. Retain hotel returns in exports.

Low-walking mode may skip optional stops but never fixed reservations. A group split needs agreement and a reunion point/time. Taxi suggestions are alternatives, not bookings. Steps are ranges, not measured fitness data: disclose whether derived from routing or broad planning estimates, and add station/indoor walking. Invalidate them after route changes.

Separate suggested mode, verified connection and live departure. Use official operators for schedules/fares. Never infer transit duration from straight-line distance. Multi-stop Google directions do not imply supported transit routing; provide single-leg transit links. If a later renderer draws dashed lines, label them as visit order only. Approximate coordinates do not identify exact entrances.

Use destination timezone and ISO dates. Check year, overnight arrivals and closures. In Japan early January, verify the specific year's holiday opening notices. Revision dependency: place/hotel/meal → stop order/map/export → legs → timing/steps → budget. Recompute or mark stale.
