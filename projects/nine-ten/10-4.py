import json
import csv
import pytest
import os
from typing import Dict, List, Any, Union
from dataclasses import dataclass
from decimal import Decimal
import yaml


@dataclass
class TestCase:
    name: str
    data: Dict[str, Any]
    expected: Dict[str, Any]
    description: str = ""
    tags: List[str] = None


class DataDrivenTestFramework:
    """数据驱动测试框架"""

    @staticmethod
    def load_test_data_from_json(file_path: str) -> List[TestCase]:
        """从 JSON 文件加载测试数据"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"JSON文件不存在: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)

        test_cases = []
        for test_data in data.get('test_cases', []):
            test_case = TestCase(
                name=test_data['name'],
                data=test_data['data'],
                expected=test_data['expected'],
                description=test_data.get('description', ''),
                tags=test_data.get('tags', [])
            )
            test_cases.append(test_case)

        return test_cases

    @staticmethod
    def load_test_data_from_csv(file_path: str) -> List[TestCase]:
        """从 CSV 文件加载测试数据"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"CSV文件不存在: {file_path}")

        test_cases = []
        with open(file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row_num, row in enumerate(reader, 1):
                test_case = TestCase(
                    name=row.get('test_name', f'TestCase_{row_num}'),
                    data=DataDrivenTestFramework._parse_csv_data(row.get('test_data', '{}')),
                    expected=DataDrivenTestFramework._parse_csv_data(row.get('expected_result', '{}')),
                    description=row.get('description', ''),
                    tags=row.get('tags', '').split(',') if row.get('tags') else []
                )
                test_cases.append(test_case)

        return test_cases

    @staticmethod
    def load_test_data_from_yaml(file_path: str) -> List[TestCase]:
        """从 YAML 文件加载测试数据"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"YAML文件不存在: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as file:
            data = yaml.safe_load(file)

        test_cases = []
        for test_data in data.get('test_cases', []):
            test_case = TestCase(
                name=test_data['name'],
                data=test_data['data'],
                expected=test_data['expected'],
                description=test_data.get('description', ''),
                tags=test_data.get('tags', [])
            )
            test_cases.append(test_case)

        return test_cases

    @staticmethod
    def _parse_csv_data(data_str: str) -> Dict[str, Any]:
        """解析CSV中的JSON格式数据"""
        try:
            return json.loads(data_str.replace("'", "\""))
        except json.JSONDecodeError:
            return {}

    @staticmethod
    def generate_test_cases(data_source: Union[str, List[TestCase]],
                            test_function: callable = None,
                            source_type: str = 'auto') -> List:
        """动态生成测试用例"""
        if isinstance(data_source, list):
            test_cases = data_source
        else:
            if source_type == 'auto':
                source_type = DataDrivenTestFramework._detect_file_type(data_source)

            if source_type == 'json':
                test_cases = DataDrivenTestFramework.load_test_data_from_json(data_source)
            elif source_type == 'csv':
                test_cases = DataDrivenTestFramework.load_test_data_from_csv(data_source)
            elif source_type == 'yaml':
                test_cases = DataDrivenTestFramework.load_test_data_from_yaml(data_source)
            else:
                raise ValueError(f"不支持的文件类型: {source_type}")

        if test_function:
            return DataDrivenTestFramework._wrap_with_pytest(test_cases, test_function)
        else:
            return test_cases

    @staticmethod
    def _detect_file_type(file_path: str) -> str:
        """自动检测文件类型"""
        ext = os.path.splitext(file_path)[1].lower()
        if ext == '.json':
            return 'json'
        elif ext == '.csv':
            return 'csv'
        elif ext in ['.yaml', '.yml']:
            return 'yaml'
        else:
            raise ValueError(f"无法识别的文件类型: {ext}")

    @staticmethod
    def _wrap_with_pytest(test_cases: List[TestCase], test_function: callable) -> List:
        """使用pytest参数化包装测试用例"""
        test_data = []
        for test_case in test_cases:
            test_data.append(pytest.param(
                test_case.data,
                test_case.expected,
                id=test_case.name,
                marks=DataDrivenTestFramework._get_pytest_marks(test_case.tags)
            ))

        return pytest.mark.parametrize("test_data,expected", test_data)(test_function)

    @staticmethod
    def _get_pytest_marks(tags: List[str]) -> List:
        """根据标签生成pytest标记"""
        marks = []
        marks_map = {
            'smoke': pytest.mark.smoke,
            'regression': pytest.mark.regression,
            'slow': pytest.mark.slow,
            'quick': pytest.mark.quick
        }

        for tag in tags:
            if tag in marks_map:
                marks.append(marks_map[tag])

        return marks

    @staticmethod
    def validate_test_data(test_cases: List[TestCase]) -> Dict[str, List[str]]:
        """验证测试数据的完整性"""
        errors = {'critical': [], 'warning': []}

        for i, test_case in enumerate(test_cases):
            if not test_case.name:
                errors['critical'].append(f"测试用例 {i}: 缺少名称")

            if not test_case.data:
                errors['warning'].append(f"测试用例 {test_case.name}: 测试数据为空")

            if not test_case.expected:
                errors['critical'].append(f"测试用例 {test_case.name}: 缺少预期结果")

        return errors

    @staticmethod
    def save_test_results(test_cases: List[TestCase], results: List[Dict], output_file: str):
        """保存测试结果"""
        output_data = []
        for test_case, result in zip(test_cases, results):
            output_data.append({
                'test_name': test_case.name,
                'description': test_case.description,
                'input_data': test_case.data,
                'expected': test_case.expected,
                'actual': result.get('actual'),
                'status': result.get('status'),
                'execution_time': result.get('execution_time'),
                'timestamp': result.get('timestamp')
            })

        with open(output_file, 'w', encoding='utf-8') as file:
            json.dump(output_data, file, indent=2, ensure_ascii=False)


class TestCalculator:
    """示例测试类"""

    @pytest.mark.parametrize("test_data,expected",
                             DataDrivenTestFramework.generate_test_cases('test_data.json'))
    def test_addition(self, test_data, expected):
        """测试加法运算"""
        result = test_data['a'] + test_data['b']
        assert result == expected['result']


if __name__ == "__main__":
    framework = DataDrivenTestFramework()

    # 示例用法
    test_cases = framework.generate_test_cases('test_data.json')
    validation_errors = framework.validate_test_data(test_cases)

    if not validation_errors['critical']:
        print("测试数据验证通过")
    else:
        print("测试数据存在严重错误:", validation_errors['critical'])