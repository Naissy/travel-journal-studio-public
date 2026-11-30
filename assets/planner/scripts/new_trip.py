#!/usr/bin/env python3
"""Create a provisional brief without inventing missing travel facts."""
import argparse
import json
from datetime import date
from pathlib import Path


def make_brief(start, end, destination):
    first, last = date.fromisoformat(start), date.fromisoformat(end)
    if last < first:
        raise ValueError('End date must not precede start date')
    return {'schemaVersion': 'planning-0.1', 'id': 'new-trip', 'title': destination+' travel plan',
            'phase': 'brief', 'brief': {'dates': {'start': start, 'end': end},
                'destination': destination, 'calendarDays': (last-first).days+1,
                'nights': (last-first).days, 'party': {'adults': None, 'rooms': None, 'bedType': None},
                'hotelBudget': {'amount': None, 'currency': None, 'basis': None},
                'minRoomAreaM2': None, 'flights': None, 'interests': [], 'walkingComfort': None},
            'assumptions': [], 'decisions': [], 'openQuestions': ['Confirm party and walking comfort',
                'Clarify budget basis and interests', 'Compare regional directions if not yet chosen'],
            'places': [], 'hotelOptions': [], 'foodRecommendations': [], 'days': [],
            'handoff': {'target': 'journal', 'status': 'pending-adapter', 'coordinatesToResolve': []}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ('start', 'end', 'destination', 'output'):
        parser.add_argument('--'+field, required=True)
    args = parser.parse_args()
    try:
        result = make_brief(args.start, args.end, args.destination)
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
        print(f'Brief created: {output}')
    except ValueError as error:
        parser.error(str(error))
