# 如何使用：中文 FMEA Analysis

本 skill 用于中文 FMEA 分析，支持 DFMEA、PFMEA 和 FMEA-MSR。输出默认使用中文，并在关键位置保留英文标准术语和缩写。

## 1. 开始一个中文 DFMEA

```text
帮我创建一个电机控制器DFMEA。
范围：功率驱动、电流采样、温度采样、控制软件。
关键功能：速度控制、过流保护、热保护、防夹保护。
```

系统会先做：

- 5T 规划。
- 术语校准。
- 结构分析。
- 功能分析。
- 失效链分析。
- S/O/D/AP 风险分析。
- 措施优化和复评。

## 2. 开始一个中文 PFMEA

```text
帮我创建一个PCB装配过程PFMEA。
过程步骤：锡膏印刷、贴片、回流焊、AOI、功能测试。
重点关注焊接缺陷、漏件、错件、极性反。
```

PFMEA 中应特别关注：

- 过程步骤和子步骤。
- 人、机、料、法、测、环。
- 预防控制和探测控制的区分。
- 对返工、报废、产线中断和客户影响的严重度评分。

## 3. 术语校准

中文会话开始时，先确认术语：

| 用户可能用语 | 推荐统一术语 | English Term | 缩写 |
|---|---|---|---:|
| 检出度、检测度 | 探测度 | Detection | D |
| 行动优先级 | 措施优先级 | Action Priority | AP |
| 故障模式 | 失效模式 | Failure Mode | FM |
| 控制措施 | 预防控制/探测控制 | Prevention/Detection Control | - |

规则：

- 首次出现写“中文 + English + 缩写”。
- 后续保持同一译法。
- 不把 AP 写成 RPN，也不只按 RPN 排序。

## 4. 评分与 AP 计算

计算单个或多个失效模式：

```bash
python scripts/calculate_fmea.py --input tests/sample_fmea_zh.json --mode all --language zh
```

输出包括：

- RPN。
- AP。
- AP 说明。
- H/M/L 分布。
- 安全关键项数量。
- 措施覆盖率。

## 5. 质量评分

```bash
python scripts/score_analysis.py --input tests/sample_fmea_zh.json --language zh
```

评分维度：

- 结构分析。
- 功能定义。
- 失效链逻辑。
- 控制识别。
- 评分一致性。
- 措施有效性。

## 6. 生成中文 HTML 报告

```bash
python scripts/generate_report.py --input tests/sample_fmea_zh.json --output tests/sample_report_zh.html --language zh
```

报告包含：

- 执行摘要。
- AP 分布。
- 完整 FMEA worksheet。
- 措施跟踪。
- 已采取措施和复评 S/O/D/AP。

## 7. JSON 数据格式

核心字段：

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

## 8. 常见质量检查

- 每个失效模式是否对应明确功能？
- 失效模式、失效影响、失效原因是否分清？
- 预防控制和探测控制是否分开？
- S/O/D 评分是否有依据？
- AP 为 H/M 的项目是否有建议措施、责任人和目标日期？
- 已完成措施是否复评 S/O/D/AP？

## 9. 参考文件

- `references/terminology-zh.md`：中英文术语表。
- `references/rating-tables.md`：中文 S/O/D/AP 评分表。
- `references/quality-rubric.md`：中文质量评分规则。
- `references/common-pitfalls.md`：中文常见错误。
- `references/examples.md`：中文示例。
- `references/knowledge-integration.md`：标准库查询规则。
