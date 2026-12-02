---
name: huixin-ui-regression-audit
description: 对慧新 LIMS、EAM、人力及复用新版慧新 UI 的 PC 系统执行专项视觉与交互回归，重点检查历史间距、卡片、表格、弹窗、主题、加载和嵌入页缺陷，并保留旧验收的四维台账与证据门禁。用于走查、复查和授权修复，不自动改变业务规则。
---
# 新慧新 UI · 跨系统专项走查

版本2026-12-02。自包含当前基线与旧走查流程。只按PC桌面验收：默认1600×900/100%，复核1920×1080、1366×768，补测1440×900。实际演示80%单独记录，不缩小通用token。默认新版；用户指定旧版则切旧版依据，不混用数值。

## 先选任务与依据
- 视觉走查/复查：读取 [跨系统40项](references/cross-system-regressions.md)、[旧流程](references/prior-acceptance-workflow.md)的盘点/布局/证据部分；只读浏览、Tab、筛选、打开关闭弹层，不执行保存、审批、删除、标已读和考试提交。只报告视觉结论。
- 完整UI业务验收：进一步读取旧流程与 [业务契约](references/business-contract-matrix.md)、[控件矩阵](references/control-matrix.md)，在已有授权和受控数据下执行交互→提交→刷新→独立回读。API成功/toast不等于持久化正确。
- 走查并修复：保留原失败证据→优先共享组件最小修复→原步骤复测→受影响页面回归。仅走查不擅自改代码。已有授权不重复询问。

新规范依次查 [框架](references/01-framework.md)、[组件](references/02-components.md)、[主题](references/03-theme.md)。最新 [HR规则](references/hr-ui-regressions-20261201.md)与 [Tab/查询边界](references/20261202-boundary-regressions.md)覆盖同scope旧约定。新版慧新表格全左对齐；分页与弹窗页脚仍右；宇树居中不套用。旧版查 [原规范索引](references/legacy-ui-spec-baseline.md)，原件缺失明确说明。

## 全局盘点与执行
1. 从真实权限菜单、路由源码和实际DOM互相补漏，列出一级/二级/详情/各Tab/弹窗/抽屉/条件区域、角色、版本、状态与入口。无权限、无数据、错误、超时、未进入分别记录，不能从分母删除。
2. 按 [范围和用例](references/inventory-and-cases.md)冻结scope.json，逐实例展开适用规则ID，再记录coverage.json。共享根因可合并问题，不可用一个示例PASS替代全部页面实例。
3. 每页至少有正常内容、局部空态、加载/失败和长内容；按风险选择组合，非所有状态笛卡尔积。先页面外框与层级，再查询/列表/分页，再每个Tab/浮层，最后浅深主题与恢复状态。骨架屏不是就绪截图。
4. 对齐检查读取实际内容bounding boxes与computed样式，包含祖先overflow/position、双层padding、库内阴影、Teleport和v-loading定位；无横溢出不等于间距正常。
5. 原问题用同角色/记录状态/版本条件复现，保留原失败、人工否、新增与未复现；无法复现不写已修复。新增问题另列，不覆盖历史记录。

## 以前走查内容继续适用
- [飞书缺陷经验](references/feishu-lessons.md)：名称/ID、配置到实例、动作资格、范围门禁、筛选导出、关联导航、可恢复错误和原反馈关闭。
- [信息结构与工具栏](references/information-hierarchy-and-toolbars.md)：分组、只读字段、主次动作与局部空态。
- [运营布局/宽表](references/operational-layout-checks.md)、[统计真实性](references/statistical-view-checks.md)：列宽/冻结/排序、期间/统计口径、图表切换/下钻和SVG最终比例。
- [留白与几何](references/component-spacing.md)：实际组间/边缘留白、混合内容垂直居中、Tab至首控件距离。
- [证据schema](references/evidence.md)：沿用schemaVersion3覆盖台账与schemaVersion1独立范围；保留旧检查器，不另造宽松PASS标准。

## 交付
使用 [报告模板](references/report-template.md)。至少表格：所属页面｜状态/问题｜原图+截图标注｜依据/修改方式｜严重度｜复测状态。附实际运行版本、视口/比例/主题、角色、全部访问/未访问范围。新增/未修复/已修复/未复现分开。

截图必须实际查看；标注不挡原问题，原图留存并脱敏。问题依据区分规范明文、用户要求与可选优化。严重度按影响：P0阻断核心任务，P1关键内容不可读/不可达，P2明显不一致/错位，P3可选精修；不因纯审美直接定阻断。

运行：`python3 scripts/check_coverage.py <run>/coverage.json --scope <run>/scope.json`。它仅校验记录/证据引用，不自动证明页面被访问或视觉通过。构建/静态/台账、真实浏览器视觉、业务E2E和部署回读分别报告；未测NOT_RUN，缺前提BLOCKED，模拟SIMULATED，不虚构PASS。
