# test_user_management.py
import pytest


class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.is_active = False

    def activate(self):
        self.is_active = True

    def deactivate(self):
        self.is_active = False

    def __eq__(self, other):
        if isinstance(other, User):
            return self.username == other.username and self.email == other.email
        return False

    def __repr__(self):
        return f"User(username='{self.username}', email='{self.email}', is_active={self.is_active})"


class UserManager:
    def __init__(self):
        self.users = []

    def add_user(self, user):
        # 检查是否已存在相同用户名的用户
        if self.find_by_username(user.username) is not None:
            raise ValueError(f"User with username '{user.username}' already exists")
        self.users.append(user)
        return user

    def find_by_username(self, username):
        for user in self.users:
            if user.username == username:
                return user
        return None

    def get_active_users(self):
        return [user for user in self.users if user.is_active]

    def get_all_users(self):
        return self.users.copy()


# Fixtures
@pytest.fixture
def user_manager():
    """提供用户管理实例"""
    return UserManager()


@pytest.fixture(params=[
    ("john_doe", "john@example.com"),
    ("alice_smith", "alice@example.com"),
    ("bob_wilson", "bob@example.com")
])
def sample_user(request):
    """提供示例用户 - 使用参数化生成多个测试用户"""
    username, email = request.param
    return User(username, email)


@pytest.fixture
def activated_user(user_factory):
    """提供已激活的用户 - 使用工厂创建新用户"""
    user = user_factory("activated_user", "activated@example.com", active=True)
    return user


@pytest.fixture
def inactive_user(user_factory):
    """提供未激活的用户"""
    user = user_factory("inactive_user", "inactive@example.com", active=False)
    return user


@pytest.fixture(scope="class")
def shared_user_manager():
    """类级别共享的用户管理器"""
    manager = UserManager()
    # 预添加一些测试用户
    test_users = [
        User("pre_user1", "pre1@example.com"),
        User("pre_user2", "pre2@example.com")
    ]
    for user in test_users:
        manager.add_user(user)
        user.activate()
    return manager


@pytest.fixture
def user_factory():
    """工厂模式fixture，用于动态创建用户"""
    created_count = 0

    def _create_user(username=None, email=None, active=False):
        nonlocal created_count
        created_count += 1
        if username is None:
            username = f"test_user_{created_count}"
        if email is None:
            email = f"{username}@example.com"
        user = User(username, email)
        if active:
            user.activate()
        return user

    return _create_user


@pytest.fixture(autouse=True)
def cleanup_test():
    """自动执行的fixture，用于测试清理"""
    # 测试前的设置
    print("\n=== 开始测试 ===")
    yield
    # 测试后的清理
    print("=== 测试结束 ===\n")


# 测试用例
class TestUserManagement:
    def test_add_user(self, user_manager, sample_user):
        """测试添加用户"""
        # 添加用户前列表为空
        assert len(user_manager.users) == 0

        # 添加用户
        added_user = user_manager.add_user(sample_user)

        # 验证添加结果
        assert added_user == sample_user
        assert len(user_manager.users) == 1
        assert user_manager.users[0].username == sample_user.username

    def test_find_user(self, user_manager, sample_user):
        """测试查找用户"""
        # 先添加用户
        user_manager.add_user(sample_user)

        # 查找存在的用户
        found_user = user_manager.find_by_username(sample_user.username)
        assert found_user is not None
        assert found_user.username == sample_user.username
        assert found_user.email == sample_user.email

        # 查找不存在的用户
        not_found_user = user_manager.find_by_username("nonexistent_user")
        assert not_found_user is None

    def test_activate_user(self, sample_user):
        """测试用户激活"""
        # 初始状态为未激活
        assert sample_user.is_active is False

        # 激活用户
        sample_user.activate()
        assert sample_user.is_active is True

        # 再次停用
        sample_user.deactivate()
        assert sample_user.is_active is False

    def test_get_active_users(self, user_manager, sample_user, activated_user, inactive_user):
        """测试获取活跃用户"""
        # 添加不同类型的用户
        user_manager.add_user(sample_user)  # 未激活的参数化用户
        user_manager.add_user(activated_user)  # 已激活的用户
        user_manager.add_user(inactive_user)  # 未激活的用户

        # 手动激活一个用户
        sample_user.activate()

        # 获取活跃用户列表
        active_users = user_manager.get_active_users()

        # 验证只有已激活用户被返回
        # 应该只有 sample_user(已激活) 和 activated_user 是活跃的
        assert len(active_users) == 2
        active_usernames = [user.username for user in active_users]
        assert sample_user.username in active_usernames
        assert activated_user.username in active_usernames
        assert inactive_user.username not in active_usernames

    def test_multiple_users_management(self, user_manager, user_factory):
        """测试多用户管理"""
        # 使用工厂创建多个用户
        users = [
            user_factory("user1", "user1@example.com", active=True),
            user_factory("user2", "user2@example.com", active=False),
            user_factory("user3", "user3@example.com", active=True)
        ]

        # 添加所有用户
        for user in users:
            user_manager.add_user(user)

        # 验证用户数量
        assert len(user_manager.users) == 3

        # 验证活跃用户数量
        active_users = user_manager.get_active_users()
        assert len(active_users) == 2

        # 验证活跃用户确实都是激活状态
        for user in active_users:
            assert user.is_active is True

    def test_add_duplicate_user(self, user_manager, sample_user):
        """测试添加重复用户"""
        user_manager.add_user(sample_user)

        # 尝试添加相同用户名的用户应该抛出异常
        duplicate_user = User(sample_user.username, "different@example.com")
        with pytest.raises(ValueError, match=f"User with username '{sample_user.username}' already exists"):
            user_manager.add_user(duplicate_user)


class TestUserManagementWithSharedFixture:
    """使用共享fixture的测试类"""

    def test_shared_manager_initial_state(self, shared_user_manager):
        """测试共享用户管理器的初始状态"""
        users = shared_user_manager.get_all_users()
        assert len(users) == 2
        assert all(user.is_active for user in users)

    def test_shared_manager_add_user(self, shared_user_manager, user_factory):
        """在共享管理器上添加新用户"""
        initial_count = len(shared_user_manager.get_all_users())

        new_user = user_factory("new_shared_user", active=True)
        shared_user_manager.add_user(new_user)

        assert len(shared_user_manager.get_all_users()) == initial_count + 1
        assert shared_user_manager.find_by_username("new_shared_user") is not None


# 参数化测试
@pytest.mark.parametrize("username,email,expected_active", [
    ("test1", "test1@example.com", True),
    ("test2", "test2@example.com", False),
    ("test3", "test3@example.com", True),
])
def test_user_activation_parametrized(username, email, expected_active):
    """参数化测试用户激活功能"""
    user = User(username, email)

    if expected_active:
        user.activate()

    assert user.is_active == expected_active
    assert user.username == username
    assert user.email == email


# 更复杂的参数化测试
@pytest.mark.parametrize("user_count,active_count", [
    (0, 0),
    (1, 0),
    (1, 1),
    (3, 2),
    (5, 3),
])
def test_active_users_count(user_manager, user_factory, user_count, active_count):
    """测试不同用户数量和激活比例"""
    # 创建指定数量的用户
    for i in range(user_count):
        is_active = i < active_count  # 前active_count个用户为激活状态
        user = user_factory(f"user_{i}", active=is_active)
        user_manager.add_user(user)

    # 验证活跃用户数量
    assert len(user_manager.get_active_users()) == active_count


if __name__ == "__main__":
    # 可以直接运行此文件进行测试
    pytest.main([__file__, "-v"])