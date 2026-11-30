#!/usr/bin/env python3
"""Validate the independent planning format, not a journal's future schema."""
import argparse
import json
import math
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import parse_qs, urlparse


def validate(plan):
    def need(condition, message):
        if not condition:
            raise ValueError(message)
    def url(value):
        parsed = urlparse(value)
        return parsed.scheme in ('http', 'https') and bool(parsed.netloc) and not parsed.username
    def iso(value):
        return date.fromisoformat(value)
    need(plan.get('schemaVersion') == 'planning-0.1', 'Expected planning-0.1 format')
    need(plan.get('phase') in ('brief', 'shortlist', 'draft', 'ready'), 'Invalid phase')
    need(plan.get('id') and plan.get('title'), 'Plan identity missing')
    brief = plan['brief']
    first, last = iso(brief['dates']['start']), iso(brief['dates']['end'])
    span = (last-first).days
    need(0 <= span <= 365, 'Invalid trip date span')
    need(brief['calendarDays'] == span+1 and brief['nights'] == span, 'Incorrect days/nights')
    for field in ('assumptions', 'decisions', 'openQuestions', 'places', 'hotelOptions', 'foodRecommendations', 'days'):
        need(isinstance(plan.get(field), list), f'{field} must be a list')
    places = {p['id']: p for p in plan['places']}
    need(len(places) == len(plan['places']), 'Duplicate place id')
    for pid, place in places.items():
        need(all(place.get(k) for k in ('nameZh', 'nameLocal', 'nameEn', 'kind', 'area', 'address')), f'{pid}: incomplete identity/address')
        need(url(place['officialUrl']), f'{pid}: invalid official URL')
        maps = urlparse(place['mapsUrl'])
        query = parse_qs(maps.query)
        need(maps.scheme == 'https' and maps.netloc == 'www.google.com' and maps.path == '/maps/search/'
             and query.get('api') == ['1'] and bool(query.get('query', [''])[0]), f'{pid}: invalid maps search URL')
        need(place['address'] in query['query'][0] and place['nameLocal'] in query['query'][0], f'{pid}: map query must identify branch and address')
        need(place.get('sources'), f'{pid}: sources missing')
        for source in place['sources']:
            need(url(source['url']) and source.get('claims'), f'{pid}: invalid source')
            iso(source['checkedAt'])
        c = place['coordinates']
        if c['status'] == 'unresolved':
            need(c['lat'] is None and c['lng'] is None, f'{pid}: unresolved coordinates must be null')
        else:
            need(c['status'] == 'verified' and c.get('sourceUrl') and url(c['sourceUrl']), f'{pid}: coordinate evidence missing')
            for key, maximum in [('lat', 90), ('lng', 180)]:
                value = c[key]
                need(type(value) in (int, float) and math.isfinite(value) and abs(value) <= maximum, f'{pid}: invalid coordinate')
    adults = brief['party']['adults']
    hotels = plan['hotelOptions']
    need(len({h['id'] for h in hotels}) == len(hotels), 'Duplicate room option id')
    for hotel in hotels:
        need(hotel['placeId'] in places and places[hotel['placeId']]['kind'] == 'hotel', 'Unknown hotel place')
        need(hotel['areaM2'] > 0 and hotel['capacityAdults'] > 0 and hotel['rooms'] > 0, 'Invalid room facts')
        need(hotel['status'] in ('candidate', 'selected', 'booked'), 'Invalid hotel state')
        if adults is not None:
            need(hotel['capacityAdults']*hotel['rooms'] >= adults, 'Insufficient hotel capacity')
        quote = hotel['quote']
        need(quote['basis'] in ('room-night', 'stay'), 'Quote basis required')
        if quote['status'] == 'unverified':
            need(quote['amount'] is None, 'Unverified quote must be null')
        else:
            need(quote['status'] == 'quoted' and type(quote['amount']) in (int, float)
                 and math.isfinite(quote['amount']) and quote['amount'] >= 0, 'Invalid price')
            stay = hotel.get('stayWindow', {'checkIn':brief['dates']['start'], 'checkOut':brief['dates']['end']})
            need(first <= iso(stay['checkIn']) < iso(stay['checkOut']) <= last, 'Invalid hotel stay window')
            need(quote['checkIn'] == stay['checkIn'] and quote['checkOut'] == stay['checkOut']
                 and quote['adults'] == adults and quote['rooms'] == hotel['rooms'], 'Quote context differs from trip')
            need(quote['currency'] and quote.get('terms'), 'Quote currency/terms required')
            iso(quote['checkedAt'])
    for anchor in plan.get('fixedHotelIds', []):
        need(any(h['id'] == anchor and h['status'] == 'booked' for h in hotels), 'Fixed hotel was removed or changed')
    if plan['phase'] in ('draft', 'ready'):
        expected = [(first+timedelta(days=n)).isoformat() for n in range(span+1)]
        need([d['date'] for d in plan['days']] == expected, 'Draft must cover all calendar days in order')
    for day in plan['days']:
        for stop in day['stops']:
            need(stop['placeId'] in places, 'Unknown itinerary place')
            need(not(stop.get('fixed') and stop.get('optional')), 'Fixed stop cannot be optional')
            need(iso(day['date']).weekday() not in places[stop['placeId']].get('usualClosedWeekdays', []), 'Stop conflicts with current usual closure; resolve or remove it')
    for meal in plan['foodRecommendations']:
        need(meal['placeId'] in places, 'Unknown food place')
        need(not meal.get('backupPlaceId') or meal['backupPlaceId'] in places, 'Unknown food backup')
    unresolved = {pid for pid, p in places.items() if p['coordinates']['status'] == 'unresolved'}
    need(set(plan['handoff']['coordinatesToResolve']) == unresolved, 'Coordinate handoff is incomplete')
    need(plan['handoff']['status'] == 'pending-adapter', 'Journal adapter is not implemented')
    if plan['phase'] == 'ready':
        need(not plan['openQuestions'] and brief['flights'] and any(h['status'] in ('selected', 'booked') for h in hotels), 'Ready plan still has key unknowns')
    return plan


def load_plan(path):
    try:
        return validate(json.loads(Path(path).read_text(encoding='utf-8')))
    except (KeyError, IndexError, TypeError) as error:
        raise ValueError('Malformed planning data: '+str(error)) from error


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan')
    args = parser.parse_args()
    try:
        plan = load_plan(args.plan)
        print(f'Valid {plan["phase"]}: {len(plan["days"])} days, {len(plan["places"])} linked places')
    except (ValueError, OSError) as error:
        parser.exit(1, str(error)+'\n')
