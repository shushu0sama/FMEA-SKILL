# 中文 FMEA 标准库集成说明

本文件说明中文 FMEA skill 如何与 standards/knowledge MCP 集成，用于标准查询、失效模式参考和评分依据补充。

## 集成目标

当知识库可用时，skill 可以：

- 查询 AIAG-VDA、ISO 26262、MIL-STD-882E 中的相关 FMEA 方法。
- 查询特定组件或过程的常见失效模式。
- 查询 S/O/D 评分定义和示例。
- 给出带来源的引用。

当知识库不可用时：

- 使用 `references/rating-tables.md` 的内置评分表和 AP 表。
- 使用 `references/common-pitfalls.md` 和 `references/examples.md`。
- 不编造标准章节号、页码或条款。

## MCP 工具接口

### knowledge_search

输入示例：

```json
{
  "query": "common failure modes for brushless DC motor controller",
  "n_results": 5,
  "filter_dict": {
    "domain": "fmea"
  }
}
```

输出期望：

```json
{
  "query": "common failure modes for brushless DC motor controller",
  "results": [
    {
      "citation": "AIAG-VDA FMEA Handbook (2019), Section 4.3.2",
      "content": "Electric motor failure modes include...",
      "relevance": "92%",
      "metadata": {
        "domain": "fmea",
        "standard": "AIAG-VDA",
        "version": "2019"
      }
    }
  ],
  "count": 5
}
```

## 会话开始检查

只检查一次：

```python
if "knowledge_search" in available_tools:
    standards_mode = True
else:
    standards_mode = False
```

中文提示：

```markdown
**标准数据库：已连接**
可查询 AIAG-VDA、ISO 26262、MIL-STD-882E。
```

或：

```markdown
**标准数据库：不可用**
本次使用 AIAG-VDA 2019 内置参考数据，不编造章节号。
```

## Step 4：失效模式查询

适用场景：

- 分析对象不熟悉。
- 用户希望参考行业常见失效模式。
- 安全关键或法规相关功能。

查询模式：

| 对象 | Query |
|---|---|
| 电机控制器 | common failure modes for electric motor controller |
| 传感器 | sensor failure modes automotive |
| 软件 | software failure modes FMEA |
| 机械件 | mechanical failure modes bearing gear |
| 焊接过程 | welding process failure modes PFMEA |

建议参数：

```json
{
  "query": "common failure modes for [component/function/process]",
  "n_results": 10,
  "filter_dict": {"domain": "fmea"}
}
```

呈现方式：

```markdown
找到 5 个相关失效模式参考：

1. Loss of speed regulation - 来源：AIAG-VDA ...
2. Sensor signal loss - 来源：ISO 26262 ...

这些是标准或行业参考模式，不替代团队对本设计/过程的具体分析。
```

## Step 5：评分标准查询

适用场景：

- 用户不确定 S/O/D 的评分边界。
- 行业或组织要求更详细的评分依据。
- 安全、法规或客户影响需要明确引用。

查询模式：

| 评分 | Query |
|---|---|
| DFMEA 严重度 | DFMEA severity rating criteria scale 1-10 |
| PFMEA 严重度 | PFMEA severity rating manufacturing criteria |
| 发生度 | FMEA occurrence rating probability |
| 探测度 | FMEA detection rating control effectiveness |
| AP | AIAG-VDA Action Priority table Severity Occurrence Detection |

注意：

- AP 计算默认使用内置表，不需要每行都查询。
- 只有用户要求标准原文或需要验证时才查询 AP。

## 中文引用规则

可用标准库结果时：

```markdown
严重度 Severity (S)：8。依据 AIAG-VDA FMEA Handbook (2019), Table 5.2，主要功能丧失。
```

不可用标准库时：

```markdown
严重度 Severity (S)：8。依据 AIAG-VDA 2019 内置参考数据，主要功能丧失。
```

禁止：

- 编造 Section、Clause、Page。
- 把非标准来源写成“标准要求”。
- 对每个 AP 计算都重复查询标准库。

## `/lookup-standard` 命令

用户可以随时请求：

```text
/lookup-standard common failure modes for hydraulic valve
/lookup-standard DFMEA severity rating 8 examples
/lookup-standard AIAG-VDA Action Priority calculation
/lookup-standard ISO 26262 motor controller diagnostic coverage
```

响应模板：

```markdown
## 标准查询：[query]

### 结果 1（92% 相关）
来源：AIAG-VDA FMEA Handbook (2019), Section X.Y

[相关内容摘要]

---
显示 1-3 条结果。需要更多可说“继续显示”。
```

无结果时：

```markdown
未找到与 “[query]” 直接相关的标准内容。

可尝试：
- 使用更通用的组件名称
- 加入行业背景，如 automotive、aerospace
- 查询评分标准而不是具体设计名
```

## 故障处理

| 情况 | 处理 |
|---|---|
| MCP 不可用 | 使用内置参考数据，明确说明不可查询标准 |
| 查询无结果 | 告知无结果，建议改写查询 |
| 查询失败 | 说明查询失败，继续使用内置资料 |
| 引用不确定 | 降级为“参考信息”，不写成强制标准要求 |

## 最佳实践

- 查询“组件/功能/过程类型”，不要查询过窄的内部项目名。
- 查询结果只作为候选，不替代团队判断。
- 引用必须贴近当前失效模式、评分或措施。
- 中文报告中保留英文标准名称，便于审查和追溯。
