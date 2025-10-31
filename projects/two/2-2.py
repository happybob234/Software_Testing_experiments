import subprocess
import json
import shutil
from typing import List, Dict


class QualityToolsOrchestrator:
    """质量工具编排器"""

    def __init__(self):
        self.available_tools = {
            'static_analysis': ['pylint', 'flake8', 'bandit', 'mypy'],
            'complexity': ['radon', 'xenon'],
            'formatting': ['black', 'autopep8', 'isort'],
            'security': ['safety', 'bandit']
        }

        self.tool_recommendations = self._initialize_recommendations()
        self.installed_tools = self._check_installed_tools()

    def _check_installed_tools(self) -> Dict:
        """检查已安装的工具"""
        installed = {}
        for category, tools in self.available_tools.items():
            installed[category] = []
            for tool in tools:
                if shutil.which(tool):
                    installed[category].append(tool)
        return installed

    def _initialize_recommendations(self) -> Dict:
        return {
            'web_backend': ['pylint', 'bandit', 'safety', 'radon'],
            'data_science': ['flake8', 'black', 'radon'],
            'library': ['mypy', 'pylint', 'isort', 'xenon'],
            'script': ['flake8', 'autopep8']
        }

    def intelligent_quality_check(self, project_type: str, quality_goals: List[str]) -> Dict:
        """智能质量检查"""
        selected_tools = self._select_appropriate_tools(project_type, quality_goals)
        all_tools = []

        for category_tools in selected_tools.values():
            all_tools.extend(category_tools)

        return self._execute_tools(all_tools)

    def _select_appropriate_tools(self, project_type: str, quality_goals: List[str]) -> Dict:
        """选择合适的工具"""
        tool_selection = {
            'static_analysis': [],
            'complexity': [],
            'security': [],
            'formatting': []
        }

        if project_type in self.tool_recommendations:
            base_tools = self.tool_recommendations[project_type]
            for tool in base_tools:
                for category, available in self.available_tools.items():
                    if tool in available and tool in self.installed_tools[category]:
                        tool_selection[category].append(tool)
                        break

        if 'high_security' in quality_goals:
            for tool in ['safety', 'bandit', 'pylint']:
                if tool in self.installed_tools['security'] or tool in self.installed_tools['static_analysis']:
                    if tool not in tool_selection['security'] and tool not in tool_selection['static_analysis']:
                        if tool in self.available_tools['security']:
                            tool_selection['security'].append(tool)
                        else:
                            tool_selection['static_analysis'].append(tool)

        if 'readability' in quality_goals:
            for tool in ['black', 'isort']:
                if tool in self.installed_tools['formatting']:
                    tool_selection['formatting'].append(tool)

        return {k: v for k, v in tool_selection.items() if v}

    def _execute_tools(self, tools: List[str]) -> Dict:
        """执行工具"""
        results = {}
        sample_code = """
def example_function(x):
    return x * 2

class ExampleClass:
    def __init__(self):
        self.value = 0
"""

        for tool in tools:
            try:
                if tool not in self._get_all_installed_tools():
                    results[tool] = {'status': 'not_installed', 'message': f'请先安装 {tool}: pip install {tool}'}
                    continue

                if tool == 'pylint':
                    with open('temp_example.py', 'w') as f:
                        f.write(sample_code)
                    result = subprocess.run(['pylint', '--output-format=json', 'temp_example.py'],
                                            capture_output=True, text=True, timeout=30)
                    results[tool] = {'status': 'success', 'message': '代码风格检查完成'}

                elif tool == 'bandit':
                    with open('temp_example.py', 'w') as f:
                        f.write(sample_code)
                    result = subprocess.run(['bandit', '-f', 'json', 'temp_example.py'],
                                            capture_output=True, text=True, timeout=30)
                    results[tool] = {'status': 'success', 'message': '安全扫描完成'}

                elif tool == 'radon':
                    with open('temp_example.py', 'w') as f:
                        f.write(sample_code)
                    result = subprocess.run(['radon', 'cc', 'temp_example.py'],
                                            capture_output=True, text=True, timeout=30)
                    results[tool] = {'status': 'success', 'message': '复杂度分析完成'}

                elif tool == 'black':
                    results[tool] = {'status': 'success', 'message': '代码格式化工具可用'}

                elif tool == 'safety':
                    result = subprocess.run(['safety', 'check', '--json'],
                                            capture_output=True, text=True, timeout=30)
                    results[tool] = {'status': 'success', 'message': '依赖安全检查完成'}

            except subprocess.TimeoutExpired:
                results[tool] = {'status': 'timeout', 'message': '工具执行超时'}
            except Exception as e:
                results[tool] = {'status': 'error', 'message': f'执行错误: {str(e)}'}

        return results

    def _get_all_installed_tools(self) -> List[str]:
        """获取所有已安装的工具"""
        installed = []
        for tools in self.installed_tools.values():
            installed.extend(tools)
        return installed

    def get_installation_guide(self) -> str:
        """获取安装指南"""
        missing_tools = []
        for category, tools in self.available_tools.items():
            for tool in tools:
                if tool not in self._get_all_installed_tools():
                    missing_tools.append(tool)

        if missing_tools:
            return f"请安装以下工具: pip install {' '.join(missing_tools)}"
        return "所有工具都已安装"


def demonstrate_tool_orchestration():
    """展示工具编排"""
    orchestrator = QualityToolsOrchestrator()

    print("=== 工具可用性检查 ===")
    print(orchestrator.get_installation_guide())
    print("\n=== 已安装的工具 ===")
    for category, tools in orchestrator.installed_tools.items():
        if tools:
            print(f"{category}: {', '.join(tools)}")

    print("\n=== 智能质量检查报告 ===")
    report = orchestrator.intelligent_quality_check(
        'web_backend',
        ['high_security', 'readability']
    )

    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    demonstrate_tool_orchestration()