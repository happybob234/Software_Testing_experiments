import subprocess
import sys


def run_tests():
    print("=== 运行天气预测模拟器测试 ===")

    commands = [
        ["pytest", "tests/", "-v"],
        ["pytest", "tests/", "--cov=weather_predictor", "--cov-report=html"],
        ["pytest", "tests/", "--cov=weather_predictor", "--cov-report=term-missing"]
    ]

    for cmd in commands:
        print(f"\n执行命令: {' '.join(cmd)}")
        print("=" * 50)
        result = subprocess.run(cmd)
        if result.returncode != 0:
            print("测试失败!")
            sys.exit(1)

    print("\n=== 所有测试通过! ===")
    print("HTML覆盖率报告已生成在 htmlcov/ 目录")


if __name__ == "__main__":
    run_tests()