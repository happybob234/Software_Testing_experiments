from pathlib import Path
import ast
import radon
from radon.complexity import cc_visit
from radon.metrics import mi_visit
from typing import Dict, List


class QualityMetricFramework:
    """质量度量基础框架"""

    def __init__(self, project_path: str):
        self.project_path = Path(project_path)

    def comprehensive_quality_analysis(self) -> Dict:
        """综合质量分析"""
        return {
            'complexity_metrics': self.analyze_complexity(),
            'maintainability_metrics': self.analyze_maintainability(),
            'testability_metrics': self.analyze_testability(),
            'readability_metrics': self.analyze_readability()
        }

    def analyze_complexity(self) -> Dict:
        """分析代码复杂度"""
        complexity_report = {
            'average_complexity': 0,
            'high_complexity_files': [],
            'total_files': 0
        }

        total_complexity = 0
        file_count = 0

        for py_file in self.project_path.rglob('*.py'):
            if not py_file.is_file():
                continue

            with open(py_file, 'r', encoding='utf-8') as f:
                source_code = f.read()

            try:
                file_complexity = 0
                blocks = cc_visit(source_code)
                for block in blocks:
                    file_complexity += block.complexity

                total_complexity += file_complexity
                file_count += 1

                if file_complexity > 10:
                    complexity_report['high_complexity_files'].append({
                        'file': str(py_file),
                        'complexity': file_complexity
                    })

            except SyntaxError:
                continue

        if file_count > 0:
            complexity_report['average_complexity'] = total_complexity / file_count
            complexity_report['total_files'] = file_count

        return complexity_report

    def analyze_maintainability(self) -> Dict:
        """分析可维护性"""
        maintainability_index = 0
        analyzed_files = 0

        for py_file in self.project_path.rglob('*.py'):
            if not py_file.is_file():
                continue

            with open(py_file, 'r', encoding='utf-8') as f:
                source_code = f.read()

            try:
                mi_score = mi_visit(source_code, True)
                maintainability_index += mi_score
                analyzed_files += 1
            except:
                continue

        avg_mi = maintainability_index / analyzed_files if analyzed_files > 0 else 0

        return {
            'maintainability_index': avg_mi,
            'maintainability_level': self.classify_maintainability(avg_mi)
        }

    def classify_maintainability(self, mi_score: float) -> str:
        """分类可维护性等级"""
        if mi_score > 85:
            return '优秀'
        elif mi_score > 65:
            return '良好'
        elif mi_score > 50:
            return '一般'
        else:
            return '需要改进'

    def analyze_testability(self) -> Dict:
        """分析可测试性"""
        test_files = list(self.project_path.rglob('test_*.py'))
        test_files.extend(list(self.project_path.rglob('*_test.py')))

        total_files = len(list(self.project_path.rglob('*.py')))

        return {
            'test_coverage_ratio': len(test_files) / total_files if total_files > 0 else 0,
            'test_files_count': len(test_files),
            'total_files_count': total_files
        }

    def analyze_readability(self) -> Dict:
        """分析可读性"""
        total_lines = 0
        code_lines = 0
        comment_lines = 0

        for py_file in self.project_path.rglob('*.py'):
            if not py_file.is_file():
                continue

            with open(py_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            total_lines += len(lines)
            for line in lines:
                stripped_line = line.strip()
                if stripped_line.startswith('#'):
                    comment_lines += 1
                elif stripped_line:
                    code_lines += 1

        comment_ratio = comment_lines / code_lines if code_lines > 0 else 0

        return {
            'comment_ratio': comment_ratio,
            'total_lines': total_lines,
            'code_lines': code_lines,
            'comment_lines': comment_lines
        }


def demonstrate_quality_metrics():
    """展示质量度量"""
    framework = QualityMetricFramework('.')
    report = framework.comprehensive_quality_analysis()

    print("=== 软件质量分析报告 ===")
    print(f"平均复杂度: {report['complexity_metrics']['average_complexity']:.2f}")
    print(f"可维护性指数: {report['maintainability_metrics']['maintainability_index']:.2f}")
    print(f"可维护性等级: {report['maintainability_metrics']['maintainability_level']}")
    print(f"测试文件比例: {report['testability_metrics']['test_coverage_ratio']:.2%}")
    print(f"注释比例: {report['readability_metrics']['comment_ratio']:.2%}")

    if report['complexity_metrics']['high_complexity_files']:
        print("\n高复杂度文件:")
        for file_info in report['complexity_metrics']['high_complexity_files']:
            print(f"  {file_info['file']}: {file_info['complexity']}")


if __name__ == "__main__":
    demonstrate_quality_metrics()