# 3 · 主题与颜色（独立可替换层）

## 主题职责
`theme.tokens.json` 是颜色单一来源，分别包含light/dark主题的77个角色；`theme.css`由脚本生成，包含所有颜色、渐变涉及的色和带色阴影。框架和组件不出现十六进制/rgb常量，只引用语义变量。尺寸、圆角、间距、字号和交互不因换主题改变。

主色替换和全盘品牌配色是不同级别：`--primary`替换操作色、导航底色、选中底色、品牌渐变、图表首系列，保持正文/中性色和红黄绿蓝业务语义稳定；`--theme-json`可进一步精确覆盖画布、文字、描边、图表全系列等角色。不会声称任意一个主色就能自动得到经人工验收的完整品牌方案。

## 默认浅色主题
| 角色/变量（均省略--ui-） | 值 | 应用 |
|---|---|---|
| canvas | #FAFCFE | 接近纯白的主画布 |
| canvas-accent | #EAF5FA | 右上轻淡蓝；径向48%范围渐隐 |
| surface | #FFFFFF | 不透明实体表面、冻结列 |
| glass-surface | rgba(255,255,255,.88) | 卡片、轻浮层、预警标签 |
| surface-muted / sunken / hover | #F4F8FB / #EDF4F8 / #ECF6FA | 分组、轨道、hover层级 |
| text-heading | #12475B | 标题、对象名 |
| text / secondary / tertiary | #203945 / #637B88 / #81949F | 正文、标签、辅助编号 |
| border / subtle / strong | #CDDFE9 / #E5EDF1 / #8CB6C9 | 卡片边、分隔、hover描边 |
| border-control | #C3DAE6 | 控件默认边框 |
| action-solid / end | #00617D / #007F96 | 主按钮110°渐变 |
| action-solid-hover | #004F68 | 主按钮hover起色 |
| action-text / hover | #006887 / #00405C | 文字操作 |
| selected-bg | #E6F4F9 | 行选中、头像辅助底 |
| success / warning / danger / info | #197652 / #946900 / #CB4551 / #297CCA | 四种语义状态 |
| success-bg / warning-bg | #E8F6EF / #FFF7E4 | 普通状态标签底 |
| danger-bg / info-bg | #FDEEF0 / #EDF5FD | 普通状态标签底 |
| table-head | #ECF3F6 | 表头表面，与正文区分 |

普通状态标签有轻语义底。预警“类型”标签采用玻璃白底、浅描边、彩色文字；不要因此把所有成功、禁用、主按钮或卡片都统一刷成白色。紧急红、关注黄、提醒蓝、总数红；总数/数字汇总与标签是不同组件，可保留对应文字等级色。

## 导航与品牌
| 角色 | 默认值 |
|---|---|
| hx-nav-start / end | #00405C / #00283A |
| hx-nav-text / muted / active | #BDD2DC / #8EB1BF / #FFFFFF |
| hx-nav-selected / border | #FFFFFF12 / #FFFFFF1C |
| hx-nav-accent | #78D6E5 |
| hx-brand-start / end | #0D8BA5 / #42BAD0 |
| hx-nav-active-surface | linear-gradient(100deg,#13829B44,#13829B1C) |
| hx-nav-selected-border | #7ED3E333 |

白色活动文字、浅描边与小圆点共同表示选中。小圆点属于导航选中提示，不是按钮下的多余色条。换色需要同步这些角色，不能只改主按钮而侧栏仍留旧品牌。

## 深色主题
支持整页主题和单个统计区域主题；整页深色不只改图表。将主题属性放在html或独立区域，浮层同步继承。

| 角色 | 深色值 |
|---|---|
| canvas / surface | #071D2D / #0C293B |
| glass-surface | rgba(12,41,59,.94) |
| surface-muted / sunken / hover | #102F43 / #082334 / #153C51 |
| text / heading | #E6F4FB |
| text-secondary / tertiary | #A6C4D3 / #8BAABB |
| border / subtle / control / strong | #345C72 / #23485D / #406E86 / #6F9EB6 |
| action-text / hover | #7AD5E3 / #A0E6F0 |
| action-solid / hover / end | #006C87 / #00556D / #007F96 |
| selected-bg / table-head | #173F51 / #103247 |
| disabled-bg / text | #102B3D / #7695A6 |
| success / warning / danger / info | #8BD6BF / #EDBB76 / #F28C97 / #80B5FF |
| success-bg / warning-bg / danger-bg / info-bg | #103D3B / #3A3427 / #402D3C / #14364C |

不得残留白色主卡、白色表格、低对比浅色文字。打印预览中的白色纸张是业务画布，按打印规范保留，不作为深色残留误报。

## 图表系列与材质
浅色：`#079BB5,#5A83DB,#68B7A4,#D5AD6C,#9C84BE,#5D9FAC,#7C929E`。
深色：`#45D6ED,#629AFF,#B2DC8A,#EDBB76,#FF8DAE,#8AD99C,#A6B2C4`。

系列使用 `data-series-1..7`，同一实体在所有图中固定角色。类别色不等于危险/成功语义色；不要将任意数据减少都画红。图表网格浅色#DFEBF1，深色#2B5368；高光浅色#B7ECF4、深色#D1F8FF。线宽、透明度、圆角归组件层。

材质：卡片backdrop blur18px，工具栏18px。弹窗采用下方2026-11-04专用角色与24px本体/4px遮罩模糊。浅色卡片阴影 `0 6px 22px rgba(18,71,91,.045)`；深色 `0 8px 26px rgba(0,9,18,.16)`。浅弹窗 `0 24px 70px rgba(10,52,72,.18)`；深弹窗 `0 24px 64px rgba(0,9,18,.48)`。轻毛玻璃不等于大面积透明；内容背景复杂时提高表面不透明度，冻结表格列使用实体surface。

## 一键使用与精确换色
在skill目录执行，所有路径可改为实际项目目录：
```bash
# 保持当前慧新配色
python3 scripts/export_ui.py --output /absolute/path/new-system/ui
# 只换主题主色，结构/组件不变
python3 scripts/export_ui.py --output /absolute/path/new-system/ui --primary '#6F42C1'
```
导出后加载 `ui-kit.css`，外层class为hx-ui。`data-hx-theme`默认light，切换为dark只改变颜色角色。
```html
<html data-hx-theme="light">
<link rel="stylesheet" href="ui/ui-kit.css">
<body class="hx-ui">...</body>
</html>
```
若只将某张统计区切深色，给其容器 `data-hx-theme="dark"`；放到body的弹窗会离开局部继承链，需在弹窗根同步当前主题。换色时不要把hx-ui字体与尺寸复制一份到theme.css。

精确角色覆盖JSON示例：
```json
{
  "light": {"canvas":"#FFFFFF","canvas-accent":"#F2F0FA","text-heading":"#42305C"},
  "dark": {"canvas":"#191526","surface":"#282039","glass-surface":"rgba(40,32,57,.94)"}
}
```
使用 `--theme-json /absolute/path/overrides.json`。允许与--primary组合，执行顺序是主色派生后再精确覆盖。只接受已知主题角色，拒绝把sidebar-width等结构变量塞进主题。

脚本会对浅/深主按钮文字与起色做4.5:1检查；浅主色会派生更深的操作色以保留白字，并报告requestedPrimary/accessibleActionPrimary。主题其余组合、hover、渐变结束色、图表、disabled与真实背景仍需人工/浏览器验收；自动检查不代表全站通过。文字通常4.5:1、大字3:1、关键非文本边界3:1是验收目标；灰色辅助文字不承载唯一关键信息。对比不足时调整主题角色，不通过加粗一切掩盖问题。

## 换色回归
同一数据、同一PC视口下比较前后：框架CSS与组件CSS字节不变；sidebar232、header70、gutter28、cardpadding24、control40、fontbody14和title28等计算值不变。再检查主按钮/hover/focus、侧栏选中、Tab、图表系列、白玻璃预警、弹窗浮层和深色表格。红黄蓝绿业务状态不被单一品牌色覆盖。允许颜色像素变化，不允许重排、跳高或操作逻辑变化。

## 深色实际效果参照
图示主题：当前深色仪表盘：画布、卡片、文字与图表同步切换。可复用渲染示例见 `assets/gallery.html`，宿主实拍证据留在本地走查记录。

界面应整体使用对应角色；不要仅给主容器变黑而保留白表格、白输入框、原色tooltip。当前系列渐变在图表中使用，不把所有正文或标签文字也做渐变。

## 本版交付验证
运行 `python3 scripts/validate_ui.py` 可复核三套主题、结构文件字节一致、颜色隔离、token与引用完整性。另已在1600×900、1920×1080、1440×900、1366×768的三套主题中实测12种组合，页签键盘、弹窗Esc与搜索空态通过。此结果仅覆盖附带组件预览，不替代目标系统接入后的业务回归。历史实测记录留本地；GitHub版通过脚本重新导出、校验，并在宿主接入后保存各自的浏览器证据。

## 2026-11-02 · 主题消费而非仅声明

主题层必须覆盖组件库实际绘制描边的方式，包括box-shadow/inset、wrapper、disabled和focus；root属性/profile与组件样式匹配。记录色值在DOM上的实际结果以及胜出的文件，不以JSON定义、CSS变量名或截图单点采色单独证明整体主题正确。

换色仅影响色值；共享布局错误应修第1/2层，不能用更浅背景掩盖。默认常规表单描边不是深灰；需要高对比的错误/焦点边保持其语义，不笼统把所有边框改浅。局部深色容器的body-mounted弹层必须转移有效主题变量；只复制根节点才识别的data属性可能不足。

## 2026-11-04 · 淡蓝玻璃弹窗颜色角色

| 角色 | 默认浅色值 | 用途 |
|---|---|---|
| dialog-glass-surface | linear-gradient(135deg, rgba(248,253,255,.92), rgba(224,242,253,.90)) | 弹窗/确认框/抽屉本体 |
| dialog-glass-border | rgba(170,207,229,.78) | 浅蓝玻璃描边 |
| dialog-panel-surface | rgba(255,255,255,.64) | 标题、尾部、内部内容卡 |
| dialog-section-surface | rgba(220,239,251,.62) | 分组标题与轻次级区域 |
| dialog-control-surface | rgba(255,255,255,.84) | 可读的输入与选中区域 |
| dialog-overlay | rgba(30,69,94,.20) | 淡蓝遮罩；不是中性黑灰半透明蒙版 |
| dialog-glass-shadow | 0 24px 72px rgba(24,76,106,.18), inset 0 1px 0 rgba(255,255,255,.90) | 轻投影和玻璃上沿高光 |

深色有对应深蓝透明角色，不能继续套用白色弹窗；此深色映射是套件颜色规则，不宣称用户当前固定浅色EAM实现了新的主题开关。模糊半径、尺寸、圆角属于组件层；颜色/透明度/带色阴影只在颜色层。

`export_ui.py --primary`同步派生浅/深弹窗色调，框架和组件文件保持不变；`--theme-json`可单独覆盖这7个角色。JSON不被浏览器直接消费，修改后必须重新导出CSS；检查实际computed样式，不能只修改JSON后即认定生效。底层产品的业务语义色不随弹窗主题改动。

2026-11-04新增的玻璃组件规则与旧版2026-10-29截图验证记录区分；历史的12组合证据不视为新版自动通过。新版单独导出、校验并对原生弹窗进行浅/深/换色验证，目标宿主仍需实际复测。
