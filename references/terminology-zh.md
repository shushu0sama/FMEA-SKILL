# FMEA 中英文关键术语表

本表用于中文 FMEA 会话的术语校准。默认输出中文，但关键标准术语首次出现时保留英文和缩写，例如：`措施优先级 Action Priority (AP)`。

## 使用规则

1. 首次出现关键术语时使用“中文推荐译名 + English Term + (Abbreviation)”。
2. 后续同一术语可使用中文推荐译名或缩写，但同一份报告中保持一致。
3. 当用户输入与推荐译名不一致时，先建立映射再继续分析。
4. 不翻译标准名称和方法名称到不可识别的程度，例如 AIAG-VDA、DFMEA、PFMEA、FMEA-MSR、RPN、AP。
5. standards MCP 不可用时，只引用“AIAG-VDA 2019 内置参考数据”，不得编造章节号。

## 核心术语

| English Term | Abbrev. | 中文推荐译名 | 可接受别名 | 使用说明 |
|---|---:|---|---|---|
| Failure Mode and Effects Analysis | FMEA | 失效模式及影响分析 | 潜在失效模式分析 | 标准方法名称，首次出现保留 FMEA。 |
| Design FMEA | DFMEA | 设计FMEA | 设计失效模式分析 | 用于产品、系统、子系统、零部件设计。 |
| Process FMEA | PFMEA | 过程FMEA | 制造过程FMEA | 用于制造、装配、检验、服务过程。 |
| FMEA for Monitoring and System Response | FMEA-MSR | 监控与系统响应FMEA | 诊断响应FMEA | 用于诊断覆盖和故障响应分析。 |
| Function | - | 功能 | 预期功能 | 建议用“动词 + 名词 + 要求”表达。 |
| Requirement | - | 要求 | 规格、规范 | 应尽量可测量、可追溯。 |
| Failure Mode | FM | 失效模式 | 故障模式 | 描述功能如何失效，不写原因。 |
| Failure Effect | - | 失效影响 | 失效后果、影响 | 描述对上一级、客户、安全、法规的后果。 |
| Failure Cause | - | 失效原因 | 原因、根因 | 描述为什么会发生，应在下一层级或原因层级。 |
| Failure Chain | - | 失效链 | 影响-模式-原因链 | 推荐表达：影响 -> 失效模式 -> 原因。 |
| Severity | S | 严重度 | 严重性 | 对最坏合理影响评分，1-10，越高越严重。 |
| Occurrence | O | 发生度 | 频度、发生频率 | 对原因发生可能性评分，1-10，越高越频繁。 |
| Detection | D | 探测度 | 检出度、探测能力 | 对当前控制发现问题的能力评分，1-10，越高越不易发现。 |
| Risk Priority Number | RPN | 风险优先数 | 风险顺序数 | 传统 S*O*D 指标，可作为参考，不替代 AP。 |
| Action Priority | AP | 措施优先级 | 行动优先级 | AIAG-VDA 2019 方法，优先考虑严重度。 |
| Prevention Control | - | 预防控制 | 预防措施、预防性控制 | 影响 O，防止原因发生或降低发生概率。 |
| Detection Control | - | 探测控制 | 检测控制、检出控制 | 影响 D，在客户受影响前发现原因或失效模式。 |
| Current Control | - | 现行控制 | 当前控制 | 包括预防控制和探测控制。 |
| Recommended Action | - | 建议措施 | 推荐措施、改进措施 | 针对 AP 为 H/M 的项目应具体、可验证、有责任人和日期。 |
| Action Owner | - | 责任人 | 措施负责人 | 建议写到具体角色或姓名。 |
| Target Date | - | 目标完成日期 | 截止日期 | 用于措施跟踪。 |
| Action Taken | - | 已采取措施 | 完成措施 | 措施关闭时记录实际完成内容。 |
| Revised Severity | S' | 复评严重度 | 改进后严重度 | 只有设计变更改变失效影响时才通常会变化。 |
| Revised Occurrence | O' | 复评发生度 | 改进后发生度 | 预防控制有效时可下降。 |
| Revised Detection | D' | 复评探测度 | 改进后探测度 | 探测控制有效时可下降。 |
| Special Characteristic | - | 特殊特性 | 关键特性 | 与安全、法规、功能、装配或客户要求相关。 |
| Critical to Quality | CTQ | 质量关键特性 | 关键质量特性 | 连接客户需求和产品/过程要求。 |
| Poka-Yoke | - | 防错 | 防呆 | 高能力预防或探测控制。 |
| End-of-Line Test | EOL Test | 终检测试 | 下线测试 | 常见探测控制。 |
| Design Verification Plan and Report | DVP&R | 设计验证计划与报告 | 设计验证报告 | DFMEA 输出常输入到 DVP&R。 |
| Advanced Product Quality Planning | APQP | 产品质量先期策划 | 先期质量策划 | FMEA 是 APQP 关键交付物。 |
| Production Part Approval Process | PPAP | 生产件批准程序 | 生产件认可 | PFMEA 常用于 PPAP 提交。 |

## 不推荐译法和歧义

| 不推荐表达 | 推荐表达 | 原因 |
|---|---|---|
| 检测度 | 探测度 Detection (D) | “检测度”容易被理解为检测强度，而 D 的方向是越高越差。 |
| 风险值代替 AP | 措施优先级 Action Priority (AP) | AP 不是 S/O/D 的乘积。 |
| 故障原因写在失效模式栏 | 失效模式与失效原因分栏 | 失效模式描述“如何失效”，原因描述“为什么失效”。 |
| 预防/探测合并为控制措施 | 分为预防控制和探测控制 | 两类控制分别影响 O 和 D。 |
| 严重度通过检验降低 | 严重度通常只能通过设计变更降低 | 检验改善的是 D，不改变失效影响本身。 |

## 术语校准输出模板

```markdown
### 术语校准 Term Calibration

| 用户用语 | 统一术语 | English Term | 缩写 | 说明 |
|---|---|---|---:|---|
| 检出度 | 探测度 | Detection | D | 本报告统一使用“探测度”，且 D 越高表示越不易探测。 |
| 行动优先级 | 措施优先级 | Action Priority | AP | 按 AIAG-VDA 2019 AP 表确定，不等同于 RPN。 |
```
