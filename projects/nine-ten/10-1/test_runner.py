#!/usr/bin/env python3
import pytest
import sys
import os
import webbrowser
from utils.test_utils import setup_logging


def run_tests():
    """最终版测试运行器 - 使用 pytest-html"""
    setup_logging()

    print("开始执行测试...")

    # 确保报告目录存在
    os.makedirs("reports", exist_ok=True)

    # 运行测试并生成 HTML 报告
    result = pytest.main([
        "tests/",
        "-v",
        "--html=reports/test_report.html",
        "--self-contained-html",
        "--tb=short",
        "--disable-warnings"
    ])

    print(f"\n测试执行完成! 结果: {result} (0表示全部通过)")

    # 生成报告后自动打开
    report_path = os.path.abspath("reports/test_report.html")
    if os.path.exists(report_path):
        print(f"HTML 报告已生成: {report_path}")
        try:
            webbrowser.open(f"file://{report_path}")
            print("正在浏览器中打开报告...")
        except Exception as e:
            print(f"无法自动打开报告: {e}")
            print(f"请手动打开: {report_path}")
    else:
        print("报告生成失败")

    return result


if __name__ == "__main__":
    sys.exit(run_tests())