import pytest
import csv
import tempfile
import shutil
from pathlib import Path


def load_user_ages(path):
    ages = []
    with open(path, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if 'age' not in row:
                raise ValueError("CSV文件缺少'age'列")
            ages.append(int(row['age']))
    return ages


@pytest.fixture(scope="function")
def temp_data_dir():
    temp_dir = Path(tempfile.mkdtemp())
    csv_file = temp_dir / "users.csv"

    with open(csv_file, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['name', 'age'])
        writer.writerow(['Alice', '25'])
        writer.writerow(['Bob', '30'])
        writer.writerow(['Charlie', '35'])

    yield temp_dir

    if temp_dir.exists():
        shutil.rmtree(temp_dir)


def test_load_user_ages_basic(temp_data_dir):
    csv_path = temp_data_dir / "users.csv"
    ages = load_user_ages(csv_path)
    assert ages == [25, 30, 35]


def test_load_user_ages_file_exists(temp_data_dir):
    csv_path = temp_data_dir / "users.csv"
    assert csv_path.exists()
    assert csv_path.is_file()


def test_load_user_ages_content_structure(temp_data_dir):
    csv_path = temp_data_dir / "users.csv"
    with open(csv_path, 'r', encoding='utf-8') as file:
        content = file.read()
        assert "name,age" in content
        assert "Alice,25" in content
        assert "Bob,30" in content


def test_load_user_ages_empty_file():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as temp_file:
        temp_file.write("name,age\n")
        temp_path = Path(temp_file.name)

    try:
        ages = load_user_ages(temp_path)
        assert ages == []
    finally:
        if temp_path.exists():
            temp_path.unlink()


def test_load_user_ages_invalid_file():
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as temp_file:
        temp_file.write("invalid,data\nrow1,row2\n")
        temp_path = Path(temp_file.name)

    try:
        with pytest.raises(ValueError, match="CSV文件缺少'age'列"):
            load_user_ages(temp_path)
    finally:
        if temp_path.exists():
            temp_path.unlink()


@pytest.fixture(scope="module")
def module_temp_dir():
    temp_dir = Path(tempfile.mkdtemp())
    yield temp_dir
    if temp_dir.exists():
        shutil.rmtree(temp_dir)


def test_module_scope_fixture(module_temp_dir):
    test_file = module_temp_dir / "test.txt"
    test_file.write_text("module scope test")
    assert test_file.exists()


class TestUserAges:
    @pytest.fixture
    def class_temp_dir(self):
        temp_dir = Path(tempfile.mkdtemp())
        csv_file = temp_dir / "class_users.csv"

        with open(csv_file, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['name', 'age'])
            writer.writerow(['David', '40'])
            writer.writerow(['Eve', '28'])

        yield temp_dir

        if temp_dir.exists():
            shutil.rmtree(temp_dir)

    def test_class_fixture(self, class_temp_dir):
        csv_path = class_temp_dir / "class_users.csv"
        ages = load_user_ages(csv_path)
        assert ages == [40, 28]


def test_fixture_cleanup_on_test_failure(temp_data_dir):
    csv_path = temp_data_dir / "users.csv"
    assert csv_path.exists()
    try:
        raise ValueError("模拟测试失败")
    except ValueError:
        pass


def test_fixture_cleanup_verification():
    initial_dirs = list(Path(tempfile.gettempdir()).glob('tmp*'))

    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        assert temp_path.exists()

    assert not temp_path.exists()


if __name__ == "__main__":
    print("=== 运行文件读写功能测试 ===")
    print("运行方式1: python three-lottery.py")
    print("运行方式2: pytest three-lottery.py -v")
    print("运行方式3: pytest three-lottery.py --setup-show -v")
    print()

    retcode = pytest.main([__file__, "-v"])

    if retcode == 0:
        print("\n=== 所有测试通过! ===")
    else:
        print(f"\n=== 测试失败，返回码: {retcode} ===")

    exit(retcode)