import logging
import json
import time
from datetime import datetime


def setup_logging(level=logging.INFO):
    """设置日志配置"""
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("test_framework.log", encoding='utf-8'),
            logging.StreamHandler()
        ]
    )


def timer(func):
    """计时装饰器"""

    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"⏱️  {func.__name__} 执行时间: {end_time - start_time:.2f}秒")
        return result

    return wrapper


def retry(max_attempts=3, delay=1, exceptions=(Exception,)):
    """重试装饰器"""

    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if attempt == max_attempts - 1:
                        raise e
                    print(f"⚠️  {func.__name__} 第 {attempt + 1} 次尝试失败: {e}")
                    time.sleep(delay)
            return None

        return wrapper

    return decorator


def validate_config(config_dict, required_keys):
    """验证配置完整性"""
    missing_keys = [key for key in required_keys if key not in config_dict]
    if missing_keys:
        raise ValueError(f"配置缺少必要参数: {missing_keys}")
    return True


def generate_test_id(prefix='TEST'):
    """生成测试ID"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    return f"{prefix}_{timestamp}"


class ConfigValidator:
    """配置验证器"""

    @staticmethod
    def validate_environment_config(config):
        required_keys = ['base_url', 'timeout', 'retry_count']
        return validate_config(config, required_keys)

    @staticmethod
    def validate_browser_config(config):
        required_keys = ['name', 'driver_class', 'options_class']
        return validate_config(config, required_keys)

    @staticmethod
    def validate_test_data(data):
        required_sections = ['global', 'users', 'test_cases']
        return validate_config(data, required_sections)