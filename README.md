#失效模式及影响分析 FMEA Skill

面向中文质量工程和研发团队的 FMEA 技能包。它基于 AIAG-VDA 7 步法，支持 DFMEA、PFMEA 和 FMEA-MSR，默认使用中文输出，并保留关键标准术语和缩写，例如 Severity (S)、Occurrence (O)、Detection (D)、Action Priority (AP)。

本项目适合用于产品设计风险分析、制造过程风险分析、APQP/PPAP 准备、控制计划输入、设计评审、过程评审和售后失效复盘。

## 项目状态

当前版本：`v1.0.0-rc`

状态：可用于内部试运行和真实项目验证。核心文档、中文模板、计算脚本、质量评分脚本和 HTML 报告生成脚本均已通过发布检查。

## 核心能力

- 中文 FMEA 工作流：规划、结构、功能、失效、风险、优化、文档。
- 术语校准：统一失效模式、失效影响、失效原因、严重度、发生度、探测度、措施优先级等中文术语。
- 标准术语保留：保留 DFMEA、PFMEA、FMEA-MSR、S/O/D、AP、RPN、AIAG-VDA、APQP、PPAP 等缩写。
- AP 风险优先级：以 Action Priority (AP) 为主，RPN 作为传统参考。
- 完整 FMEA 工作表报告：包含功能、失效模式、影响、原因、预防控制、探测控制、S/O/D、RPN、AP、建议措施、责任人、目标日期、已采取措施和复评。
- 中文质量评分：按结构分析、功能定义、失效链逻辑、控制识别、评分一致性、措施有效性六个维度评分。
- 本地报告生成：从 JSON 数据生成中文 HTML 报告。

## 适用场景

- 中文 DFMEA：系统、子系统、零部件和软件设计风险。
- 中文 PFMEA：制造、装配、检验、维修和服务过程风险。
- 中文 FMEA-MSR：诊断覆盖、监控逻辑、降级策略和系统响应。
- APQP/PPAP 资料准备。
- 既有 FMEA 审查、补全、评分和措施跟踪。

## 快速开始

向支持 skills 的智能体说明你的分析对象：

```text
帮我创建一个车窗电机控制器的 DFMEA。
范围：功率驱动、电流采样、温度采样、LIN 通信和控制软件。
关键功能：速度控制、过流保护、热保护、防夹保护。
请使用中文输出，并保留 Severity (S)、Occurrence (O)、Detection (D)、Action Priority (AP) 等关键术语。
```

推荐输出前先做术语校准：

| 用户可能用语 | 推荐统一术语 | English Term | 缩写 |
|---|---|---|---:|
| 检出度、检测度 | 探测度 | Detection | D |
| 行动优先级 | 措施优先级 | Action Priority | AP |
| 故障模式 | 失效模式 | Failure Mode | FM |

## 本地命令

进入项目目录：

```bash
cd FMEA分析SKILL
```

计算 AP/RPN 和风险摘要：

```bash
python scripts/calculate_fmea.py --input tests/sample_fmea_zh.json --mode all --language zh
```

执行质量评分：

```bash
python scripts/score_analysis.py --input tests/sample_fmea_zh.json --language zh
```

生成中文 HTML 报告：

```bash
python scripts/generate_report.py --input tests/sample_fmea_zh.json --output tests/sample_report_zh.html --language zh
```

运行发布检查：

```bash
python tests/test_skill_release.py
```

预期结果：

```text
ALL RELEASE CHECKS PASSED
```

## 数据格式

输入数据使用 JSON。核心字段示例：

```json
{
  "id": "ZH-FM-001",
  "function": "控制电机转速，使车窗按指令平稳升降",
  "failure_mode": "电机无法转动",
  "effect": "车窗无法升降，用户无法关闭车窗",
  "cause": "功率MOSFET开路导致驱动电流中断",
  "severity": 7,
  "occurrence": 4,
  "detection": 4,
  "prevention_controls": "功率器件降额设计；电路热仿真",
  "detection_controls": "台架功能测试；EOL功能测试",
  "recommended_action": "增加功率器件开路诊断",
  "action_owner": "张工",
  "target_date": "2026-08-15",
  "action_taken": "",
  "revised_severity": null,
  "revised_occurrence": null,
  "revised_detection": null
}
```

可从 `assets/fmea_template_zh.json` 开始创建自己的 FMEA 数据。

## 报告内容

HTML 报告包含：

- 执行摘要。
- AP 分布。
- 措施完成进度。
- 完整 FMEA 工作表。
- 措施跟踪。
- 已采取措施和复评 S/O/D/AP。

示例报告位于：

```text
tests/sample_report_zh.html
```

## 文件结构

```text
FMEA分析SKILL/
├── SKILL.md
├── HOW_TO_USE.md
├── README.md
├── assets/
│   ├── fmea_template.json
│   └── fmea_template_zh.json
├── references/
│   ├── terminology-zh.md
│   ├── rating-tables.md
│   ├── quality-rubric.md
│   ├── common-pitfalls.md
│   ├── examples.md
│   ├── knowledge-integration.md
│   └── content-coverage.md
├── scripts/
│   ├── calculate_fmea.py
│   ├── score_analysis.py
│   └── generate_report.py
└── tests/
    ├── sample_fmea_zh.json
    ├── test_skill_release.py
    ├── calc_result_zh.json
    ├── score_result_zh.txt
    └── sample_report_zh.html
```

## 参考文档

- `SKILL.md`：智能体使用的主说明。
- `HOW_TO_USE.md`：中文使用方式和命令。
- `references/terminology-zh.md`：中英文术语表。
- `references/rating-tables.md`：S/O/D 评分表和 AP 决策表。
- `references/quality-rubric.md`：FMEA 质量评分标准。
- `references/common-pitfalls.md`：常见错误和纠正方法。
- `references/examples.md`：DFMEA、PFMEA、FMEA-MSR 和反例。
- `references/knowledge-integration.md`：标准库查询和引用规则。
- `references/content-coverage.md`：与英文 FMEA skill 的内容覆盖关系。

## 发布检查

发布前至少运行：

```bash
python tests/test_skill_release.py
```

该检查覆盖：

- `SKILL.md` frontmatter。
- 必需文件。
- 中文文档覆盖率。
- 关键行为规则。
- JSON 样例解析。
- Python 脚本编译。
- AP/RPN 计算、质量评分和 HTML 报告生成。

## 依赖

- Python 3.9 或更高版本。
- 仅使用 Python 标准库。

## 标准与引用说明

本项目内置 AIAG-VDA 2019 方法的参考化评分表和 AP 决策逻辑，用于辅助分析和报告生成。若需要正式标准引用，应以组织购买或授权的标准原文为准。

当 standards/knowledge MCP 不可用时，报告应写“依据 AIAG-VDA 2019 内置参考数据”，不得编造章节号、页码或条款。

## 贡献

欢迎提交：

- 新行业示例。
- 更完整的中文术语映射。
- 更严格的评分校验。
- 报告模板改进。
- 真实项目中发现的常见错误。

建议提交前运行：

```bash
python tests/test_skill_release.py
```

## 许可证

开源前请在仓库根目录补充 `LICENSE` 文件，并在此处声明许可证类型。

当前 README 不预设许可证。
