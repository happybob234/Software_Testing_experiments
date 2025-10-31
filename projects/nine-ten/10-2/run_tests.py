#!/usr/bin/env python3
import pytest
import sys
import os
import webbrowser
import subprocess
import time


def setup_logging():
    """设置日志"""
    import logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("test_framework.log", encoding='utf-8'),
            logging.StreamHandler()
        ]
    )


def check_dependencies():
    """检查依赖"""
    try:
        import pytest_html
        print("✅ pytest-html 可用")
        return True
    except ImportError:
        print("❌ pytest-html 未安装，正在安装...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pytest-html"])
            print("✅ pytest-html 安装成功")
            return True
        except:
            print("❌ pytest-html 安装失败")
            return False


def run_tests():
    """多环境多浏览器测试框架运行器"""
    setup_logging()

    print("🚀 启动多环境多浏览器测试框架")
    print("=" * 60)

    # 显示框架信息
    try:
        from config.browsers import BrowserConfig
        from config.environments import EnvironmentConfig

        print("📋 框架配置信息:")
        print(f"   支持的浏览器: {', '.join(BrowserConfig.get_available_browsers())}")
        print(f"   支持的环境: {', '.join(EnvironmentConfig.ENVIRONMENTS.keys())}")
    except Exception as e:
        print(f"⚠️ 框架信息显示失败: {e}")

    print("=" * 60)

    # 确保报告目录存在
    os.makedirs("reports", exist_ok=True)
    print("✅ 创建reports目录")

    # 检查依赖
    if not check_dependencies():
        print("❌ 依赖检查失败，使用基础模式运行")
        result = pytest.main(["tests/", "-v", "--tb=short"])
    else:
        # 运行测试并生成 HTML 报告
        print("📊 开始执行测试并生成报告...")
        result = pytest.main([
            "tests/",
            "-v",
            "--html=reports/test_report.html",
            "--self-contained-html",
            "--tb=short",
            "--disable-warnings"
        ])

    print(f"\n🎉 测试执行完成! 退出码: {result}")

    # 检查报告是否生成
    report_path = os.path.abspath("reports/test_report.html")
    if os.path.exists(report_path):
        print(f"📄 HTML 报告已生成: {report_path}")
        print("文件大小:", os.path.getsize(report_path), "字节")

        try:
            webbrowser.open(f"file://{report_path}")
            print("🌐 正在浏览器中打开报告...")
        except Exception as e:
            print(f"⚠️ 无法自动打开报告: {e}")
            print(f"请手动打开: {report_path}")
    else:
        print("❌ 报告生成失败，可能的原因:")
        print("   - pytest-html 插件未正确安装")
        print("   - 测试执行被中断")
        print("   - 文件权限问题")

        # 尝试生成简单报告
        generate_simple_report()

    return result


def generate_simple_report():
    """生成简单文本报告"""
    print("\n📝 生成简单文本报告...")
    report_content = f"""
多环境多浏览器测试框架 - 测试报告
生成时间: {time.strftime('%Y-%m-%d %H:%M:%S')}
框架状态: 测试执行完成
报告文件: 由于pytest-html问题，HTML报告生成失败
建议: 手动安装 pytest-html: pip install pytest-html
    """

    with open("reports/simple_report.txt", "w", encoding="utf-8") as f:
        f.write(report_content)

    print("✅ 简单文本报告已生成: reports/simple_report.txt")


if __name__ == "__main__":
    sys.exit(run_tests())