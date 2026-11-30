# Visual and functional acceptance

验收目标是随附 baseline 的完成度，不要求不同旅行拥有相同景点、人物或天数。每项填写 pass / fail / not-tested / not-applicable（说明理由），附截图或操作证据。没有新旅行实测时仅能宣布模板／Skill 校验完成。

## 视觉必选

- 桌面 1440×1000：打开的左右两页手帐，中缝、纸张和页边；左页日记右页地图，避免普通 dashboard。
- 手机 390×844、窄屏 360：当天阅读无横向溢出，底部日期切换可触达，标题先于照片。
- 米白点阵、棕色文字、彩色日期标签、胶带与 collage；字体和英文细节继承基准。不得退化到全像素主题。
- 当天日期＋地点标题、中英地点名；照片和插画清晰，有留白，文字不被裁掉。
- 时间轴分段用色；步数大数字与估算范围；美食有店铺、照片和资料。
- 默认右页手绘地图有地理感与路线，插画可放大，热点不遮挡重要内容。
- 不恢复已删除的七枚集章、兴趣支线、冗余路线选择栏。

## 功能必选

- 每天切换、直达日期链接、返回曾打开日期正确；天数来自数据。
- 每个插画热点、索引按钮都开正确卡片；重复酒店停留显示各自时间。
- 卡片照片、介绍、预约、官网和导航可用，关闭返回原阅读位置；键盘可用。
- 插画／地理／全程／路线可切换；地理图看全标记，按钮不被地图覆盖。
- 地图 API 不可用仍可读插画、日程和地点资料；无凭据时不加载付费服务。
- 真实线路只有核验成功才显示；交通服务支持范围当次核实，失败诚实降级。
- 随身册入口、搜索、日语／当地语言、货币换算、天气状态正确。
- Family 为可选；开启时人物一致，互动可用，未提供 MBTI 不擅自填写。
- 留言等云功能开启时验证跨会话持久化；未配置不是“已通过”。

## 性能和来源

- 冷启动只请求当前日期的大插画；切换才请求对应日期，地图未打开无隐藏地图瓦片请求。
- 缩略图、懒加载、WebP、字体和关键样式保持本地；放大图仍清晰。
- 不先闪旧版布局，不错误缓存旧 UI；静态资产有版本标记，图片尺寸固定防跳动。
- 地点与分店正确，来源日期可追溯，图片署名保留；无旧旅行私密安排泄漏。

## 验证方法

解包前 check_package；解包后按 maintenance 构建测试。浏览器检查桌面和手机截图，对每一天点击至少一个热点（完整交付遍历全部热点）、卡片关闭、地图切换、放大、日期切换。检查网络记录中隐藏图片和地图请求，模拟服务失败与缺少 key。线上发布后另测公开网址；本地通过不等于线上通过。

最终报告明确：基准版本、新行程范围、已通过项目、未验证服务、截图路径、源码与访问入口。不能以“构建通过”替代视觉一致性。

## Client-flow acceptance

- Reuse supplied details; batch only missing user-owned questions, with useful recommendations.
- “I do not know” triggers comparison/defaults, not another demand for the same data.
- Full-journal scope proceeds from planning to production without a repeated “continue” gate.
- Ask once about custom pixel characters before people-bearing illustration generation; pending is neither consent nor refusal. A requested character module is not silently omitted.
- Hotel or booking changes update affected views together; preserve unaffected art.
- planning-0.1 and journal-model have matching trip facts and revision; draft travel status is distinct from verified UI.
- Run behavior-tests.md after changes to these decisions; report simulated versus real user and live-service coverage accurately.

- Pixel characters include a solo/team introduction; optional MBTI is user-supplied. Preference pentagons have five labeled axes and textual values, no fabricated missing scores. See traveler-profiles.md.

- Pocket guide content, phrases and currency follow actual destinations; test cross-country switching and FX unavailable/stale states. Retain attribution and source dates. See destination-pocket.md.

- 默认按 loading-performance.md 优化，检查冷/热加载、手机慢网、首屏请求量、图片清晰度和热点对齐；原图保留，隐藏日期不批量下载。
