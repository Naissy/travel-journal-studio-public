import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlencode

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from new_trip import make_brief
from validate_plan import validate
from export_plan import export


def fixture():
    p = make_brief('2030-02-01', '2030-02-03', 'Synthetic City')
    p['phase'] = 'draft'
    p['brief']['party'] = {'adults':2,'rooms':1,'bedType':'twin'}
    p['places'] = [{'id':'hotel','nameZh':'测试酒店','nameLocal':'Test Hotel','nameEn':'Test Hotel',
        'kind':'hotel','area':'Synthetic district','address':'1 Example Road',
        'officialUrl':'https://example.com/hotel',
        'mapsUrl':'https://www.google.com/maps/search/?'+urlencode({'api':1,'query':'Test Hotel 1 Example Road'}),
        'sources':[{'url':'https://example.com/hotel','checkedAt':'2029-01-01','claims':'Synthetic test fixture, not a real venue'}],
        'coordinates':{'lat':None,'lng':None,'status':'unresolved'},'why':'Synthetic','caveat':'Synthetic'}]
    p['hotelOptions'] = [{'id':'room','placeId':'hotel','roomName':'Twin','areaM2':22,'beds':'2 single beds',
        'capacityAdults':2,'rooms':1,'stationAccess':'Synthetic','tradeoff':'Synthetic','status':'candidate',
        'quote':{'status':'unverified','amount':None,'currency':'JPY','basis':'room-night'}}]
    p['days'] = [{'date':f'2030-02-0{i}','title':'Example','summary':'Synthetic','stops':[{'placeId':'hotel','period':'Evening','purpose':'Synthetic'}],
                 'mealNote':'Flexible','transportNote':'Unverified','paceNote':'Flexible'} for i in range(1,4)]
    p['handoff']['coordinatesToResolve']=['hotel']
    return p


class WorkflowTest(unittest.TestCase):
    def test_dates_only_remain_incomplete(self):
        p=make_brief('2030-01-03','2030-01-10','Japan')
        self.assertEqual((p['brief']['calendarDays'],p['brief']['nights']),(8,7))
        self.assertIsNone(p['brief']['party']['adults'])
        self.assertIsNone(p['brief']['hotelBudget']['amount'])
        self.assertEqual(validate(p)['phase'],'brief')

    def test_unknown_year_not_assumed(self):
        with self.assertRaises(ValueError): make_brief('01-03','01-10','Japan')

    def test_reversed_dates_rejected(self):
        with self.assertRaises(ValueError): make_brief('2030-02-03','2030-02-01','Japan')

    def test_daily_coverage(self):
        p=fixture(); p['days'].pop(1)
        with self.assertRaisesRegex(ValueError,'all calendar days'): validate(p)

    def test_price_not_invented(self):
        p=fixture(); p['hotelOptions'][0]['quote']['amount']=900
        with self.assertRaisesRegex(ValueError,'must be null'): validate(p)

    def test_room_capacity(self):
        p=fixture(); p['brief']['party']['adults']=3
        with self.assertRaisesRegex(ValueError,'capacity'): validate(p)

    def test_same_name_wrong_branch_map_rejected(self):
        p=fixture(); p['places'][0]['mapsUrl']='https://www.google.com/maps/search/?api=1&query=Test+Hotel+Another+City'
        with self.assertRaisesRegex(ValueError,'branch and address'): validate(p)

    def test_coordinates_never_guessed(self):
        p=fixture(); p['places'][0]['coordinates']['lat']=35
        with self.assertRaisesRegex(ValueError,'must be null'): validate(p)

    def test_source_required(self):
        p=fixture(); p['places'][0]['sources']=[]
        with self.assertRaisesRegex(ValueError,'sources missing'): validate(p)

    def test_fixed_booking_survives_revision(self):
        p=fixture(); p['fixedHotelIds']=['room']; p['hotelOptions'][0]['status']='booked'
        validate(p)
        p['hotelOptions'][0]['status']='candidate'
        with self.assertRaisesRegex(ValueError,'Fixed hotel'): validate(p)

    def test_closure_conflict(self):
        from datetime import date
        p=fixture(); p['places'][0]['usualClosedWeekdays']=[date(2030,2,1).weekday()]
        with self.assertRaisesRegex(ValueError,'closure'): validate(p)

    def test_ready_requires_decisions(self):
        p=fixture(); p['phase']='ready'
        with self.assertRaisesRegex(ValueError,'unknowns'): validate(p)

    def test_lossless_export_and_no_overwrite(self):
        p=fixture()
        with tempfile.TemporaryDirectory() as tmp:
            source=Path(tmp)/'source.json'; output=Path(tmp)/'export'
            source.write_text(json.dumps(p),encoding='utf-8')
            export(source,output)
            self.assertEqual(json.loads((output/'plan.json').read_text()),p)
            self.assertIn(p['places'][0]['mapsUrl'],(output/'places.csv').read_text())
            self.assertIn('双床',(output/'plan.md').read_text())
            with self.assertRaisesRegex(ValueError,'empty'): export(source,output)


if __name__=='__main__': unittest.main()
