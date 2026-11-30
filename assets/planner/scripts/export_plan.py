#!/usr/bin/env python3
"""Export a validated plan into Markdown, JSON and linked places CSV."""
import argparse
import csv
import json
from datetime import date
from pathlib import Path
from validate_plan import load_plan


def md(value):
    return str(value).replace('<', '&lt;').replace('>', '&gt;').replace('|', '\\|').replace('[', '\\[').replace(']', '\\]').replace('\n', ' ')


def link(label, url):
    return '['+md(label)+'](<'+url.replace('>', '%3E').replace('<', '%3C')+'>)'


def markdown(plan):
    brief = plan['brief']
    party = brief['party']
    budget = brief['hotelBudget']
    budget_text = '待确认' if budget['amount'] is None else f'{budget["amount"]:,.0f} {budget["currency"]} / '+{'room-night':'每间每晚','stay':'整个住宿阶段'}.get(budget['basis'],str(budget['basis']))
    phase = {'brief':'需求整理','shortlist':'候选比较','draft':'可调整草案','ready':'规划完成'}[plan['phase']]
    bed = {'twin':'双床','double':'大床'}.get(party['bedType'], party['bedType'] or '待确认')
    lines = ['# '+md(plan['title']), '', f'{brief["dates"]["start"]} — {brief["dates"]["end"]} · {brief["calendarDays"]} 天 / {brief["nights"]} 晚 · {phase}', '',
             '## 已确认需求', '', f'- 人数：{party["adults"] if party["adults"] is not None else "待确认"}；房间：{party["rooms"] if party["rooms"] is not None else "待确认"}；床型：{md(bed)}',
             '- 目的地：'+md(brief['destination']), '- 兴趣：'+md('、'.join(brief['interests'])),
             '- 酒店预算：'+md(budget_text), '- 房间面积要求：'+(md(brief['minRoomAreaM2'])+'㎡' if brief['minRoomAreaM2'] is not None else '待确认'), '', '## 安排建议', '']
    lines += ['- '+md(x) for x in plan['decisions']]
    lines += ['', '## 假设与待确认', '']+['- '+md(x) for x in plan['assumptions']+plan['openQuestions']]
    places = {p['id']: p for p in plan['places']}
    lines += ['', '## 酒店候选比较', '', '以下面积与交通来自所列官方来源；无同日期报价时不保证预算内或有房。', '', '| 酒店 / 房型 | 面积与床型 | 交通 | 取舍 | 指定日期价格 |', '|---|---|---|---|---|']
    for h in plan['hotelOptions']:
        p = places[h['placeId']]
        quote = h['quote']
        price = '待查，房态未确认' if quote['status'] == 'unverified' else f'{quote["amount"]} {quote["currency"]} / {quote["basis"]}'
        lines += ['| '+ ' | '.join([link(p['nameZh'], p['officialUrl'])+' / '+md(h['roomName']), md(str(h['areaM2'])+'㎡；'+h['beds']), md(h['stationAccess']), md(h['tradeoff']), md(price)])+' |']
    lines += ['', '## 每日规划', '']
    for day in plan['days']:
        weekday = '一二三四五六日'[date.fromisoformat(day['date']).weekday()]
        lines += ['### '+day['date']+' 周'+weekday+' · '+md(day['title']), '', md(day['summary']), '']
        for stop in day['stops']:
            p = places[stop['placeId']]
            lines += ['- '+md(stop['period'])+'：'+link(p['nameZh'], p['mapsUrl'])+('（可选）' if stop.get('optional') else '')+' — '+md(stop['purpose'])]
        lines += ['', '**用餐**：'+md(day['mealNote']), '', '**交通**：'+md(day['transportNote']), '', '**节奏**：'+md(day['paceNote']), '']
    lines += ['## 美食选择', '']
    for food in plan['foodRecommendations']:
        p = places[food['placeId']]
        lines += ['- '+link(p['nameZh'], p['officialUrl'])+' · '+md(food['type'])+'：'+md(food['bestFor'])+'；建议 '+md(food['suggestedDay'])]
        if food.get('backupPlaceId'):
            backup = places[food['backupPlaceId']]
            lines += ['  - 备选：'+link(backup['nameZh'], backup['mapsUrl'])]
    lines += ['', '## 地点资料库（全部保留网址）', '']
    for p in plan['places']:
        lines += ['### '+md(p['nameZh'])+' / '+md(p['nameEn']), '', md(p['nameLocal'])+' · '+md(p['area']), '', '地址：'+md(p['address']), '', md(p['why']), '', '留意：'+md(p['caveat']), '', link('官网', p['officialUrl'])+' · '+link('Google Maps', p['mapsUrl']), '']
        lines += ['- '+link('来源', s['url'])+'（核查 '+s['checkedAt']+'）：'+md(s['claims']) for s in p['sources']]
        lines += ['']
    lines += ['## 后续导入', '', '地点网址和地址已保存。坐标未核实时留空；Maps 搜索链接不是已核实的 Place ID。手帐接口确定后再做导入适配，本轮未修改或部署手帐。', '']
    return '\n'.join(lines)


def export(path, directory):
    plan = load_plan(path)
    output = Path(directory)
    if output.exists() and any(output.iterdir()):
        raise ValueError('Use a new or empty output directory to preserve existing files')
    output.mkdir(parents=True, exist_ok=True)
    (output/'plan.json').write_text(json.dumps(plan, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    (output/'plan.md').write_text(markdown(plan), encoding='utf-8')
    with (output/'places.csv').open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.writer(handle)
        writer.writerow(['id', 'name_zh', 'name_local', 'name_en', 'kind', 'address', 'official_url', 'google_maps_url', 'latitude', 'longitude', 'coordinate_status', 'sources'])
        for p in plan['places']:
            row = [p['id'], p['nameZh'], p['nameLocal'], p['nameEn'], p['kind'], p['address'], p['officialUrl'], p['mapsUrl'], p['coordinates']['lat'], p['coordinates']['lng'], p['coordinates']['status'], json.dumps(p['sources'], ensure_ascii=False)]
            writer.writerow(["'"+v if isinstance(v, str) and v[:1] in '=+-@' else v for v in row])
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    try:
        print('Exported: '+str(export(args.plan, args.output)))
    except (ValueError, OSError) as error:
        parser.exit(1, str(error)+'\n')
