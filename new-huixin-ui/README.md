# 新慧新 UI

2026-12-02，三模块：框架、组件、独立主题颜色。入口 [SKILL.md](SKILL.md)。

保留原13项防复发规则，并加入 [40项跨系统细化](references/cross-system-regressions.md) 和HR/查询边界最新适配；新版慧新各表列全左对齐，分页与对话框尾保留右对齐。

```sh
python3 scripts/export_ui.py --output /absolute/path/ui-kit
python3 scripts/export_ui.py --output /absolute/path/ui-kit --primary '#6F42C1'
python3 scripts/validate_ui.py
```

默认仅PC。框架与组件不随主题换色改变；保留原API、业务及权限。素材是虚拟样例及已有示例资产，历史验证输出有原日期，不代表目标系统当前通过。企业原始PDF留在本地完整包，公开包使用旧版摘要索引。专项复查另见同仓库 huixin-ui-regression-audit。
