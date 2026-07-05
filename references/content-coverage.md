# 中文 Skill 内容覆盖说明

本文件用于确认中文 FMEA skill 与英文 FMEA skill 的内容对应关系。中文版本不是逐字翻译，而是中文主文档重写，并保留关键英文标准术语和缩写。

| 英文 skill 内容 | 中文 skill 对应文件 | 覆盖说明 |
|---|---|---|
| SKILL.md 总流程 | `SKILL.md` | 覆盖输入安全、标准库状态、术语校准、AIAG-VDA 7 步法、评分、AP、优化、文档输出 |
| How to Use | `HOW_TO_USE.md` | 覆盖 DFMEA/PFMEA/FMEA-MSR 的中文启动方式、命令、JSON 字段和质量检查 |
| README | `README.md` | 覆盖 skill 定位、快速开始、目录结构和版本记录 |
| Rating Tables | `references/rating-tables.md` | 覆盖 DFMEA/PFMEA 的 S/O/D 评分表、AP 决策表和 RPN 参考 |
| Quality Rubric | `references/quality-rubric.md` | 覆盖六个质量维度、1-5 分标准、总分计算和等级解释 |
| Common Pitfalls | `references/common-pitfalls.md` | 覆盖 12 类常见错误、示例和纠正方法 |
| Examples | `references/examples.md` | 覆盖 DFMEA、PFMEA、FMEA-MSR 和反例 |
| Knowledge Integration | `references/knowledge-integration.md` | 覆盖 standards/knowledge MCP 查询、引用规则、失败处理和 `/lookup-standard` |
| 中文术语 | `references/terminology-zh.md` | 英文 skill 没有对应文件；中文 skill 新增，用于术语校准 |

## 保留英文术语的原因

以下术语必须保留英文或缩写，便于与 AIAG-VDA、APQP、PPAP、DVP&R、ISO 26262 等资料对齐：

- DFMEA、PFMEA、FMEA-MSR
- Severity (S)、Occurrence (O)、Detection (D)
- Action Priority (AP)、Risk Priority Number (RPN)
- Prevention Control、Detection Control
- AIAG-VDA、APQP、PPAP、DVP&R

## 覆盖检查命令

```bash
python -m py_compile scripts/calculate_fmea.py scripts/score_analysis.py scripts/generate_report.py
python scripts/calculate_fmea.py --input tests/sample_fmea_zh.json --mode all --language zh --output tests/calc_result_zh.json
python scripts/score_analysis.py --input tests/sample_fmea_zh.json --language zh --output tests/score_result_zh.txt
python scripts/generate_report.py --input tests/sample_fmea_zh.json --output tests/sample_report_zh.html --language zh
```
