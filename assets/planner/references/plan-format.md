# Experimental planning interchange: planning-0.1

Keep planning data independent of journal layout. Do not promise direct import until an adapter is implemented against the journal's final contract.

Top level:
- schemaVersion: planning-0.1; id; title; phase: brief/shortlist/draft/ready.
- brief: dates {start,end}, destination, party {adults,rooms,bedType}, hotelBudget {amount,currency,basis}, minRoomAreaM2, interests, flights (null when unknown).
- assumptions, openQuestions, decisions: string arrays. Days require calendar dates in destination timezone.
- places: array of stable IDs, nameZh, nameLocal, nameEn, kind, area, address, officialUrl, mapsUrl, sources [{url,checkedAt,claims}], coordinates {lat,lng,status}; status is unresolved or verified. Include why, caveat, optional details. URLs must refer to the correct branch; Maps search URLs aren't verified Place IDs.
- hotelOptions: id, placeId, roomName, areaM2, beds, capacityAdults, rooms, stationAccess, tradeoff, status (candidate/selected/booked), quote {status,amount,currency,basis}. Unverified quote amount must be null. For quoted prices add checkIn/checkOut/adults/rooms/checkedAt/terms.
- days: date, title, area, summary, stops [{placeId,period,purpose,optional}], mealNote, transportNote, paceNote. Empty place IDs are not allowed; flexible meals/transfers belong in notes, not fabricated venues. List backups as alternatives, not mandatory stops.
- foodRecommendations: placeId, type, bestFor, suggestedDay, backupPlaceId or null.
- handoff: target journal, status pending-adapter, coordinatesToResolve list of place IDs. No journal-specific CSS, image paths, or page layout.

A brief may omit all candidate arrays; incomplete facts remain null. A draft covers every day but can have unchosen hotels and unknown flights, labeled as such. Ready requires resolved key decisions and a selected/confirmed hotel; readiness does not mean booked. Protect explicitly booked hotel IDs when revising.

No secret tokens, actual names, confirmation numbers or original bookings are required. Store live user trial files outside the distributable skill. Google map search URLs are formed using branch name plus address, safely URL-encoded; never use a generic city link for a shop. Preserve source/check dates across revisions.
