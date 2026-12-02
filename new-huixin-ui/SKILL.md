---
name: new-huixin-ui
description: "将已确认的慧新 PC 管理系统 UI 迁移到其他系统，或按其走查。包含固定框架、完整组件、可单独替换的浅深主题；适用于慧新风格改版、跨系统统一与主题换色，保留原业务功能和操作逻辑。"
---
# 慧新 UI · 三层复用 Skill

当前基线：2026-10-29；实现一致性修订：2026-12-02。基线内容：慧新 LIMS 与已确认的人力 UI 共性。以当前运行版本、实际计算样式及本 Skill 的 v2 资产为准；旧截图仅用于指定细节。外部演示地址见 references/01-framework.md。Skill 不携带业务数据、账号、后端或发布授权。

## 1. 框架：保持布局与文字体系
读取 [01-framework.md](references/01-framework.md)。统一 PC 页面壳、字号与字重、内容边距、侧边栏、顶栏、等高栅格、主从详情及信息层级。只以 PC 桌面视角验证：1600×900，复核 1920×1080、1440×900、1366×768；浏览器默认 100%。外部演示已按用户要求独立固定 80%，不把其物理截图尺寸当作字号 token。

迁移前列明现有路由、业务事件、权限、表格列和状态。先记录实际启用的profile/theme、样式来源与有效展示比例，不能只以token文件存在判断新版已生效。默认仅替换视觉层；不增删业务字段、不改变保存/审批/查询/导出逻辑。输出当前实现到规范组件的映射。已有技术栈优先复用，不为换 UI 重建系统。

## 2. 组件：保持尺寸、状态与交互规则
读取 [02-components.md](references/02-components.md)，按目标页面选择所需组件。按钮、输入、表格、页签、卡片、弹窗、状态、图标、图表全部使用共享 token；迁移组件库时映射宿主属性和变量，不只覆盖表面颜色。包含功能组件的视觉壳与交互契约，复杂业务能力由原系统实现。

框架无关实现：`assets/v2/framework.css`、`assets/v2/components.css`、`assets/v2/icons.svg`；`assets/gallery.html` 可直接打开预览常用组件和主题切换。当前真实页面截图在 `assets/current-reference/`。禁止用 emoji、多色装饰图标替代单色实心 SVG。禁止页签底部再附一条高亮色块。

先读取 [实现防复发规则注册表](references/implementation-pitfalls.json)，并按第2部分的已知问题防复发规则检查有界查询宽度、数据行高度预算、Element Plus实际描边和弹层主题。走查采用本部分末尾清单，记录实际页面、状态、截图、问题和修改方式。没有访问或操作的页面标为未验证；不能把 demo 的只读能力说成完整业务能力。

## 3. 颜色：独立主题，一键替换
读取 [03-theme.md](references/03-theme.md)。所有色值只进入 `assets/v2/theme.tokens.json` 或导出的 `theme.css`；布局与组件 CSS 不写品牌色常量。默认白色与少量淡蓝、深青侧栏；弹窗采用2026-11-04确认的淡蓝毛玻璃材质。支持全局与局部深色。

导出默认完整套件：
```bash
python3 scripts/export_ui.py --output /absolute/path/to/ui-kit
```
仅替换主题主色：
```bash
python3 scripts/export_ui.py --output /absolute/path/to/ui-kit --primary '#6F42C1'
```
精确覆盖主题角色：
```bash
python3 scripts/export_ui.py --output /absolute/path/to/ui-kit --theme-json /absolute/path/theme-overrides.json
```
运行时仅切换 `data-hx-theme="light|dark"`。输出四个样式文件（框架 token、框架、组件、颜色）及单入口 `ui-kit.css`、图标与示例。主题变更不改字体、间距、组件布局或功能；明暗模式属于颜色层。浅主色会生成满足按钮文字对比的深色操作色，并在结果中报告映射。

完成时说明修改范围与实测结果、组件覆盖和未验证部分。用户只要求局部修改时仅改指定区域。用户明确按旧版走查时改用 [旧版 PDF 基线](references/legacy-ui-spec-baseline.md) 与随附 PDF，不将旧版数值混入新版三层规范。

## 慧新已确认的实施防复发规则

执行新版慧新迁移或走查时，读取 [2026-12-01 HR 三端规则](references/hr-ui-regressions-20261201.md)。其中明确的列表全左对齐规则取代此前慧新数字/操作右对齐约定；其他系统保留宿主约定。包含加载时页签定位、查询/分页对齐、卡片留白、弹窗、树搜索框与 iframe 的实际状态检查。

Read [2026-12-02 boundary regressions](references/20261202-boundary-regressions.md) when auditing Huixin card Tabs, pagers, inline queries and teleported filters.

## 跨系统已修问题集成（2026-12-02）
实施前读取 [跨系统防复发目录](references/cross-system-regressions.md)，再用 [40项规则数据](references/cross-system-regressions.json) 绑定本次页面实例。三层框架/组件/主题继续独立；旧13项规则仍保留。最新HR全左对齐、36px紧凑查询组与卡片Tab高度预算按明确作用域应用，不覆盖编辑表单、分页、打印画布和其他profile。

按问题选适配层：`assets/adapters/huixin-element-plus-list-stability.scss`（表格/分页/行布局）、`assets/adapters/huixin-query-boundaries.scss`（查询与高级浮层），先映射宿主class再引用；不能把适配文件存在等同于实际生效。
