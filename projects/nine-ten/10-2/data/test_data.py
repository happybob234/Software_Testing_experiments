import json
import os
import yaml
from datetime import datetime


class TestDataManager:
    """测试数据管理方法"""

    def __init__(self, environment='test', data_format='json'):
        self.environment = environment
        self.data_format = data_format
        self.data_dir = os.path.join(os.path.dirname(__file__), 'test_data')
        self._ensure_data_dir()
        self._load_test_data()

    def _ensure_data_dir(self):
        """确保数据目录存在"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            self._create_sample_data()

    def _create_sample_data(self):
        """创建示例测试数据"""
        sample_data = {
            'global': {
                'timeout': 30,
                'retry_count': 3,
                'supported_browsers': ['chrome', 'firefox', 'edge']
            },
            'users': {
                'admin_user': {
                    'username': 'admin',
                    'password': 'admin123',
                    'email': 'admin@example.com',
                    'role': 'administrator'
                },
                'standard_user': {
                    'username': 'user',
                    'password': 'user123',
                    'email': 'user@example.com',
                    'role': 'user'
                },
                'test_user': {
                    'username': 'test',
                    'password': 'test123',
                    'email': 'test@example.com',
                    'role': 'tester'
                }
            },
            'test_cases': {
                'smoke_test': {
                    'name': '冒烟测试',
                    'priority': 'high',
                    'estimated_time': 300
                },
                'regression_test': {
                    'name': '回归测试',
                    'priority': 'medium',
                    'estimated_time': 1800
                },
                'compatibility_test': {
                    'name': '兼容性测试',
                    'priority': 'low',
                    'estimated_time': 3600
                }
            },
            'environments': {
                'dev': {
                    'base_url': 'https://dev.example.com',
                    'api_key': 'dev_key_123'
                },
                'test': {
                    'base_url': 'https://test.example.com',
                    'api_key': 'test_key_456'
                },
                'prod': {
                    'base_url': 'https://example.com',
                    'api_key': 'prod_key_789'
                }
            }
        }

        # 保存为 JSON
        with open(os.path.join(self.data_dir, 'test_data.json'), 'w', encoding='utf-8') as f:
            json.dump(sample_data, f, indent=2, ensure_ascii=False)

        # 保存为 YAML
        with open(os.path.join(self.data_dir, 'test_data.yaml'), 'w', encoding='utf-8') as f:
            yaml.dump(sample_data, f, default_flow_style=False, allow_unicode=True)

    def _load_test_data(self):
        """加载测试数据"""
        if self.data_format == 'json':
            file_path = os.path.join(self.data_dir, 'test_data.json')
        else:
            file_path = os.path.join(self.data_dir, 'test_data.yaml')

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                if self.data_format == 'json':
                    self.data = json.load(f)
                else:
                    self.data = yaml.safe_load(f)
        except FileNotFoundError:
            self.data = {}
            print(f"⚠️ 测试数据文件不存在: {file_path}")

    def get_user_data(self, user_type='standard_user'):
        """获取用户数据"""
        users = self.data.get('users', {})
        return users.get(user_type, {})

    def get_environment_data(self, environment=None):
        """获取环境特定数据"""
        env = environment or self.environment
        environments = self.data.get('environments', {})
        return environments.get(env, {})

    def get_test_config(self, test_type='smoke_test'):
        """获取测试配置"""
        test_cases = self.data.get('test_cases', {})
        return test_cases.get(test_type, {})

    def get_global_config(self):
        """获取全局配置"""
        return self.data.get('global', {})

    def save_test_result(self, test_name, result, metadata=None):
        """保存测试结果"""
        result_data = {
            'test_name': test_name,
            'environment': self.environment,
            'result': result,
            'timestamp': datetime.now().isoformat(),
            'metadata': metadata or {}
        }

        results_file = os.path.join(self.data_dir, 'test_results.json')

        # 读取现有结果
        if os.path.exists(results_file):
            with open(results_file, 'r', encoding='utf-8') as f:
                results = json.load(f)
        else:
            results = []

        # 添加新结果
        results.append(result_data)

        # 保存结果
        with open(results_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

    def generate_test_report(self):
        """生成测试报告"""
        results_file = os.path.join(self.data_dir, 'test_results.json')
        if not os.path.exists(results_file):
            return "暂无测试结果"

        with open(results_file, 'r', encoding='utf-8') as f:
            results = json.load(f)

        # 统计结果
        total_tests = len(results)
        passed_tests = len([r for r in results if r['result'] == 'PASS'])
        failed_tests = len([r for r in results if r['result'] == 'FAIL'])

        report = {
            'summary': {
                'total_tests': total_tests,
                'passed_tests': passed_tests,
                'failed_tests': failed_tests,
                'success_rate': (passed_tests / total_tests * 100) if total_tests > 0 else 0
            },
            'details': results
        }

        return report