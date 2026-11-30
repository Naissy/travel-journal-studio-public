# Data handoff and baseline adapter

规划输入沿用 assets/planner/references/plan-format.md 的 planning-0.1；不要改名后假称能直接喂给现有生成器。

新行程目录保存 plan.json 和 journal-model.json。后者建议 schemaVersion=journal-1，包含：
- trip：唯一 id、标题、start/end、目的地时区、预算币种、语言。
- travelers：唯一 id、显示名、兴趣、体力；人物素材可为空。
- places：稳定 id、具体分店、中英当地名称、地址、坐标及证据、官网、地图搜索链接、sources/checkedAt、状态。
- days：id、真实 date、标题、区域、visits、foodChoices、weather、walkingEstimate、collage。
- visits：独立 visitId、placeId、到达／离开时间或窗口、预约约束、optional、同伴；重复访问同一地点不能共用 visitId。
- legs：fromVisitId/toVisitId、mode、durationEstimate、verifiedRoute 或 null、来源日期、示意／真实状态。
- artwork：dayId、src、尺寸、contentVersion、caption、hotspots [{visitId,rect:[x,y,w,h]}]；百分比坐标在 0–100 内。
- assets：用途、来源许可／生成信息、文件路径、尺寸、hash。

此为适配目标约定，当前不包含已完成的通用转换程序。实现时校验引用唯一、日期连续覆盖旅行、热点不越界、预订不丢失、私人地址不出现在公开数据；每项校验结果写入验收记录。

## 公开示例文件对应关系

example/studio/journal-model.json 保存示例数据；journal.js / journal.css 保存交互与样式；build.py 复制作者文件至 site/。插画和字体位于 site/assets。当前八天日期标签和部分文字仍针对关西示例，必须逐项适配。不要把示例特定构建器当作通用导入器。规划数据依旧单独校验后再映射到展示数据。

## Synchronized revisions

Use `journey-state.json` to record a data revision and per-output revision; keep these workflow fields outside strict planning-0.1 payloads. `plan.json` remains the validated planning source of truth; `journal-model.json` is its explicit enriched projection (artwork, hotspots, visual assets). Do not leave plan.json at an empty-day shortlist while claiming the populated website represents the current complete plan.

For every change: update planning facts → validate planning-0.1 → derive/reconcile journal-model by stable placeId/visitId → update maps, cards and affected art → export plan.md / places.csv → record matching revision. Before delivery compare trip dates, number of days, selected places, booking states and time constraints across both files. An unexplained mismatch fails handoff. A trip-specific adapter may implement this; do not claim a universal importer exists merely because this contract is documented.

Keep decision state separate from verification: recommended/selected/booked describes user choice, whereas verified/unknown/stale describes evidence. A selected hotel without a reservation stays unbooked. Coordinate evidence must identify the place, not merely an embedded map viewport center; ambiguous matches remain unresolved.
