# Travel Planner · 从零旅行规划（测试版）

这一版先验证：**出行信息 → 候选比较 → 完整旅行规划 → 独立规划文件**。手帐导入等格式稳定后再实现，不包含网站模板或部署。

将 `travel-planner` 文件夹放入宿主支持的 skills 目录，例如 Codex 的 `~/.codex/skills/`，重新加载后使用：

> 用 $travel-planner 帮我规划 2030 年 4 月 8–12 日大阪和京都旅行。2 人、1 间双床，人民币每晚约 1200 元，20㎡左右、近车站；喜欢平价古着、二手 CCD、文创、和牛、寿司和甜品。每个地点保留官网与地图网址。

也可以只给日期，先比较目的地，再逐步补齐偏好。酒店比较使用具体房型；未来价格、库存、航班时间未知时不会编造。

输出：plan.md、plan.json、places.csv。JSON 独立保存地点 ID、名称、分店、地址、官网、地图搜索链接、核查日期、房型/菜单来源，给后续手帐导入准备资料。没有查证的坐标留空，不冒充精确地图标记。

## 检查

需要 Python 3.10+，无第三方依赖：

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_plan.py /path/to/plan.json
python3 scripts/export_plan.py /path/to/plan.json --output /tmp/plan-export
python3 scripts/audit_public_export.py .
```

本包没有私人站点历史、家庭照片或真实订单。用户的试跑结果保存在包外，不自动成为开源示例。不联网的脚本只负责日期、数据检查与导出；事实研究由助手完成。实验格式 planning-0.1 不承诺直接兼容尚未规范的手帐。

原创代码与文档使用 MIT License；参考项目见 THIRD_PARTY.md。未来手帐导入与实时价格服务需要各自的适配与验证。
