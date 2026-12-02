# 新版慧新 PC 验收基线（2026-12-02）

以本目录01-framework / 02-components / 03-theme、HR 20261201、边界20261202和cross-system-regressions为当前规则。最新慧新表格各列全左对齐，分页及弹窗尾仍右；紧凑查询可统一36，普通40、行内32。弹窗blur24、mask4，区别于普通卡片。各角色不得混用旧版或宇树居中要求。

`huixin-baseline.json`为随包当前设计token快照，`huixin-rules.json`是原有规则索引；新增40项见`cross-system-regressions.json`。规则是预期不是执行记录。默认1600×900/100%，复核1920×1080、1366×768并补测1440×900；80%仅指定演示站。

旧版按legacy-ui-spec-baseline的原文依据。旧PDF未随此审查包复制时，需要从目标项目或用户取得；无法取得标基线缺失，禁止按新版假装旧版通过。

执行与状态见prior-acceptance-workflow；视觉只读不自动执行写操作。实际geometry、computed、截图、角色、运行版本、持久化证据分别记录，不将台账校验当浏览器通过。
