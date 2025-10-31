import subprocess
import sys


def run_tests():
    print("=== 运行情感分析微服务测试 ===")

    commands = [
        ["pytest", "test_sentiment_analysis.py", "-v"],
        ["pytest", "test_sentiment_analysis.py", "--cov=main", "--cov-report=html"],
        ["pytest", "test_sentiment_analysis.py", "--cov=main", "--cov-report=term-missing"]
    ]

    for cmd in commands:
        print(f"\n执行命令: {' '.join(cmd)}")
        print("=" * 60)
        result = subprocess.run(cmd)
        if result.returncode != 0:
            print("测试失败!")
            return

    print("\n=== 所有测试通过! ===")
    print("HTML覆盖率报告已生成在 htmlcov/ 目录")


if __name__ == "__main__":
    run_tests()