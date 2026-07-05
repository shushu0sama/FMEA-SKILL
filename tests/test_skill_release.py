#!/usr/bin/env python3
"""Release checks for the Chinese FMEA skill."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def assert_true(condition, message):
    if not condition:
        raise AssertionError(message)


def read_text(path):
    return path.read_text(encoding="utf-8")


def cjk_ratio(text):
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
    letters = len(re.findall(r"[A-Za-z]", text))
    return cjk / max(cjk + letters, 1)


def run(command):
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    env["FMEA_REPORT_GENERATED_AT"] = "2026-07-05 00:00"
    result = subprocess.run(
        command,
        cwd=ROOT,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    assert_true(result.returncode == 0, f"Command failed: {' '.join(command)}\n{result.stdout}")
    return result.stdout


def check_frontmatter():
    text = read_text(ROOT / "SKILL.md")
    match = re.match(r"^---\n(.*?)\n---", text, re.S)
    assert_true(match is not None, "SKILL.md missing YAML frontmatter")
    frontmatter = match.group(1)
    assert_true("name: fmea-analysis-zh" in frontmatter, "Skill name must be fmea-analysis-zh")
    assert_true("description: Use when" in frontmatter, "Description must start with Use when")
    assert_true(len(frontmatter) <= 1024, "Frontmatter exceeds 1024 characters")


def check_required_files():
    required = [
        "SKILL.md",
        "README.md",
        "HOW_TO_USE.md",
        "references/terminology-zh.md",
        "references/rating-tables.md",
        "references/quality-rubric.md",
        "references/common-pitfalls.md",
        "references/examples.md",
        "references/knowledge-integration.md",
        "references/content-coverage.md",
        "assets/fmea_template_zh.json",
        "tests/sample_fmea_zh.json",
        "tests/sample_pfmea_zh.json",
        "tests/sample_low_quality_zh.json",
        "tests/raw_request_dfmea_zh.md",
        "tests/raw_request_pfmea_zh.md",
        "tests/expected_skill_behavior.md",
        "scripts/calculate_fmea.py",
        "scripts/score_analysis.py",
        "scripts/generate_report.py",
    ]
    for rel in required:
        assert_true((ROOT / rel).exists(), f"Missing required file: {rel}")


def check_chinese_doc_coverage():
    thresholds = {
        "SKILL.md": 0.35,
        "README.md": 0.18,
        "HOW_TO_USE.md": 0.35,
        "references/rating-tables.md": 0.50,
        "references/quality-rubric.md": 0.70,
        "references/common-pitfalls.md": 0.70,
        "references/examples.md": 0.70,
        "references/knowledge-integration.md": 0.25,
        "references/terminology-zh.md": 0.40,
    }
    for rel, minimum in thresholds.items():
        ratio = cjk_ratio(read_text(ROOT / rel))
        assert_true(ratio >= minimum, f"{rel} Chinese coverage too low: {ratio:.2f} < {minimum:.2f}")


def check_behavior_guidance():
    skill = read_text(ROOT / "SKILL.md")
    required_phrases = [
        "术语校准",
        "AIAG-VDA 7 步法",
        "失效影响 Failure Effect <- 失效模式 Failure Mode <- 失效原因 Failure Cause",
        "预防控制 Prevention Controls",
        "探测控制 Detection Controls",
        "措施优先级 Action Priority (AP)",
        "不编造标准章节号",
        "复评 S/O/D/AP",
    ]
    for phrase in required_phrases:
        assert_true(phrase in skill, f"SKILL.md missing guidance phrase: {phrase}")


def check_json_inputs():
    for rel in ["assets/fmea_template_zh.json", "tests/sample_fmea_zh.json", "tests/sample_pfmea_zh.json"]:
        data = json.loads(read_text(ROOT / rel))
        assert_true(data.get("fmea_type") in {"DFMEA", "PFMEA", "FMEA-MSR"}, f"Invalid fmea_type in {rel}")
        assert_true(data.get("failure_modes"), f"No failure modes in {rel}")
        for item in data["failure_modes"]:
            for field in ["id", "function", "failure_mode", "effect", "cause", "severity", "occurrence", "detection"]:
                assert_true(field in item, f"{rel} item missing field: {field}")


def check_prompt_scenarios():
    dfmea = read_text(ROOT / "tests/raw_request_dfmea_zh.md")
    pfmea = read_text(ROOT / "tests/raw_request_pfmea_zh.md")
    expected = read_text(ROOT / "tests/expected_skill_behavior.md")

    assert_true("DFMEA" in dfmea and "车窗电机控制器" in dfmea, "Raw DFMEA prompt should describe a realistic Chinese task")
    assert_true("PFMEA" in pfmea and "回流焊" in pfmea, "Raw PFMEA prompt should describe a realistic Chinese process task")

    for phrase in ["5T", "术语校准", "结构分析", "功能分析", "失效分析", "风险分析", "优化", "JSON", "HTML"]:
        assert_true(phrase in expected, f"Expected behavior checklist missing: {phrase}")


def check_scripts_and_outputs():
    run([sys.executable, "-m", "py_compile", "scripts/calculate_fmea.py", "scripts/score_analysis.py", "scripts/generate_report.py"])
    run([sys.executable, "scripts/calculate_fmea.py", "--input", "tests/sample_fmea_zh.json", "--mode", "all", "--language", "zh", "--output", "tests/calc_result_zh.json"])
    run([sys.executable, "scripts/score_analysis.py", "--input", "tests/sample_fmea_zh.json", "--language", "zh", "--output", "tests/score_result_zh.txt"])
    run([sys.executable, "scripts/generate_report.py", "--input", "tests/sample_fmea_zh.json", "--output", "tests/sample_report_zh.html", "--language", "zh"])
    run([sys.executable, "scripts/calculate_fmea.py", "--input", "tests/sample_pfmea_zh.json", "--mode", "all", "--language", "zh", "--output", "tests/calc_result_pfmea_zh.json"])
    run([sys.executable, "scripts/score_analysis.py", "--input", "tests/sample_pfmea_zh.json", "--language", "zh", "--output", "tests/score_result_pfmea_zh.txt"])
    run([sys.executable, "scripts/generate_report.py", "--input", "tests/sample_pfmea_zh.json", "--output", "tests/sample_report_pfmea_zh.html", "--language", "zh"])
    run([sys.executable, "scripts/score_analysis.py", "--input", "tests/sample_low_quality_zh.json", "--language", "zh", "--output", "tests/score_result_low_quality_zh.txt"])

    calc = json.loads(read_text(ROOT / "tests/calc_result_zh.json"))
    assert_true(calc["summary"]["total_failure_modes"] >= 10, "Large Chinese sample should have at least 10 failure modes")
    assert_true(calc["summary"]["action_priority_distribution"]["H"] >= 1, "Sample should include High AP items")

    pfmea_calc = json.loads(read_text(ROOT / "tests/calc_result_pfmea_zh.json"))
    assert_true(pfmea_calc["fmea_type"] == "PFMEA", "PFMEA calculation should preserve input fmea_type")
    assert_true(pfmea_calc["summary"]["total_failure_modes"] >= 6, "PFMEA sample should have at least 6 failure modes")
    assert_true(pfmea_calc["summary"]["action_priority_distribution"]["H"] >= 1, "PFMEA sample should include High AP items")

    score = read_text(ROOT / "tests/score_result_zh.txt")
    assert_true("状态: PASS" in score, "Quality score should pass")

    report = read_text(ROOT / "tests/sample_report_zh.html")
    for label in [
        "编号 ID",
        "功能 Function",
        "失效模式 Failure Mode",
        "预防控制 Prevention Controls",
        "探测控制 Detection Controls",
        "复评 S/O/D/AP",
        "措施跟踪",
    ]:
        assert_true(label in report, f"Report missing label: {label}")

    pfmea_report = read_text(ROOT / "tests/sample_report_pfmea_zh.html")
    for label in ["PFMEA", "锡膏", "回流焊", "预防控制 Prevention Controls"]:
        assert_true(label in pfmea_report, f"PFMEA report missing label/content: {label}")

    low_quality = read_text(ROOT / "tests/score_result_low_quality_zh.txt")
    score_match = re.search(r"(?:总体得分|鎬讳綋寰楀垎):\s*([0-9.]+)/100", low_quality)
    assert_true(score_match is not None, "Low quality score report should include an overall score")
    assert_true(float(score_match.group(1)) < 70, "Low quality sample should fail the release quality threshold")


def main():
    checks = [
        check_frontmatter,
        check_required_files,
        check_chinese_doc_coverage,
        check_behavior_guidance,
        check_json_inputs,
        check_prompt_scenarios,
        check_scripts_and_outputs,
    ]
    for check in checks:
        check()
        print(f"PASS {check.__name__}")
    print("ALL RELEASE CHECKS PASSED")


if __name__ == "__main__":
    main()
