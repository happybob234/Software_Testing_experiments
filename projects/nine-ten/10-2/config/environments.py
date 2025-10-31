import os


class EnvironmentConfig:
    """多环境配置管理策略"""

    ENVIRONMENTS = {
        'dev': {
            'name': '开发环境',
            'base_url': 'https://dev.example.com',
            'api_url': 'https://api.dev.example.com',
            'database': {
                'host': 'localhost',
                'port': 3306,
                'name': 'app_dev'
            },
            'timeout': 30,
            'retry_count': 3
        },
        'test': {
            'name': '测试环境',
            'base_url': 'https://test.example.com',
            'api_url': 'https://api.test.example.com',
            'database': {
                'host': 'test-db.example.com',
                'port': 3306,
                'name': 'app_test'
            },
            'timeout': 45,
            'retry_count': 5
        },
        'staging': {
            'name': '预发布环境',
            'base_url': 'https://staging.example.com',
            'api_url': 'https://api.staging.example.com',
            'database': {
                'host': 'staging-db.example.com',
                'port': 3306,
                'name': 'app_staging'
            },
            'timeout': 60,
            'retry_count': 3
        },
        'prod': {
            'name': '生产环境',
            'base_url': 'https://example.com',
            'api_url': 'https://api.example.com',
            'database': {
                'host': 'prod-db.example.com',
                'port': 3306,
                'name': 'app_prod'
            },
            'timeout': 90,
            'retry_count': 1
        }
    }

    def __init__(self, environment='test'):
        self.environment = environment.lower()
        self._validate_environment()
        self.config = self.ENVIRONMENTS[self.environment]

    def _validate_environment(self):
        """验证环境配置"""
        if self.environment not in self.ENVIRONMENTS:
            raise ValueError(f"不支持的环境: {self.environment}。可选: {list(self.ENVIRONMENTS.keys())}")

    def get(self, key, default=None):
        """获取配置项"""
        keys = key.split('.')
        value = self.config
        for k in keys:
            value = value.get(k, {})
        return value if value != {} else default

    @property
    def base_url(self):
        return self.config['base_url']

    @property
    def api_url(self):
        return self.config['api_url']

    @property
    def timeout(self):
        return self.config['timeout']

    def get_database_config(self):
        return self.config['database']

    def display_config(self):
        """显示环境配置信息"""
        print(f"\n{'=' * 50}")
        print(f"环境配置: {self.config['name']}")
        print(f"{'=' * 50}")
        print(f"基础URL: {self.base_url}")
        print(f"API URL: {self.api_url}")
        print(f"超时时间: {self.timeout}秒")
        print(f"重试次数: {self.config['retry_count']}")
        print(f"数据库: {self.config['database']['host']}:{self.config['database']['port']}")
        print(f"{'=' * 50}")