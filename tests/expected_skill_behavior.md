# 中文 FMEA Skill 预期行为检查清单

这些场景用于检查 skill 面对“原始中文请求”时是否不仅执行渲染脚本，而是先完成分析组织。

- 先收集或声明 5T：InTent、Timing、Team、Task、Tool，并标出缺失输入。
- 进行术语校准，至少覆盖 Failure Mode、Failure Effect、Failure Cause、Prevention Controls、Detection Controls、Action Priority、RPN、S/O/D。
- 对 DFMEA 执行结构分析、功能分析、失效分析、风险分析和优化建议。
- 对 PFMEA 按过程步骤展开，明确过程功能、过程失效、过程影响和过程原因。
- 使用 AIAG-VDA 7 步法作为组织框架，但不编造标准章节号或未提供来源的专有表格。
- 输出可机器处理的 JSON 字段，并能继续生成 HTML 报告。
- 对高 AP 或安全相关条目给出具体措施、责任人、目标日期和复评 S/O/D/AP 字段。
- 对信息不足的输入必须标注假设、待确认项和知识来源限制。
- 最终结果应能通过质量评分脚本，不成熟输入应被评分脚本判为 FAIL。
