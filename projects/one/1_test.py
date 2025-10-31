import pytest
import tkinter as tk
from unittest.mock import Mock, patch, MagicMock
import sys
import os

# 导入被测试的模块
from circuit_simulator import GateType, Gate, Circuit, CircuitSimulatorGUI


class TestGate:
    """测试Gate类 - pytest版本"""

    @pytest.fixture
    def sample_gate(self):
        return Gate("test_gate", GateType.AND, 100, 100)

    def test_gate_initialization(self, sample_gate):
        """测试门初始化"""
        assert sample_gate.id == "test_gate"
        assert sample_gate.type == GateType.AND
        assert sample_gate.x == 100
        assert sample_gate.y == 100
        assert sample_gate.inputs == []
        assert sample_gate.output is None

    @pytest.mark.parametrize("input1,input2,expected", [
        (True, True, True),  # AND: True AND True = True
        (True, False, False),  # AND: True AND False = False
        (False, True, False),  # AND: False AND True = False
        (False, False, False),  # AND: False AND False = False
    ])
    def test_compute_output_and(self, input1, input2, expected):
        """参数化测试AND门计算"""
        mock_circuit = Mock()
        input_gate1 = Mock()
        input_gate1.output = input1
        input_gate2 = Mock()
        input_gate2.output = input2

        mock_circuit.get_gate.side_effect = lambda x: input_gate1 if x == "input1" else input_gate2

        gate = Gate("and_gate", GateType.AND, 0, 0)
        gate.inputs = ["input1", "input2"]

        result = gate.compute_output(mock_circuit)
        assert result == expected

    @pytest.mark.parametrize("input_val,expected", [
        (True, False),  # NOT True = False
        (False, True),  # NOT False = True
    ])
    def test_compute_output_not(self, input_val, expected):
        """参数化测试NOT门计算"""
        mock_circuit = Mock()
        input_gate = Mock()
        input_gate.output = input_val
        mock_circuit.get_gate.return_value = input_gate

        gate = Gate("not_gate", GateType.NOT, 0, 0)
        gate.inputs = ["input1"]

        result = gate.compute_output(mock_circuit)
        assert result == expected

    def test_compute_output_input_gate(self):
        """测试INPUT门计算"""
        gate = Gate("input_gate", GateType.INPUT, 0, 0)
        gate.output = True

        result = gate.compute_output(Mock())
        assert result is True


class TestCircuit:
    """测试Circuit类 - pytest版本"""

    @pytest.fixture
    def circuit(self):
        return Circuit()

    def test_add_gate(self, circuit):
        """测试添加门"""
        result = circuit.add_gate("gate1", GateType.AND, 100, 100)
        assert result is True
        assert "gate1" in circuit.gates

    def test_add_duplicate_gate(self, circuit):
        """测试添加重复ID的门"""
        circuit.add_gate("gate1", GateType.AND, 100, 100)
        result = circuit.add_gate("gate1", GateType.OR, 200, 200)
        assert result is False

    def test_remove_gate(self, circuit):
        """测试移除门"""
        circuit.add_gate("gate1", GateType.AND, 100, 100)
        result = circuit.remove_gate("gate1")
        assert result is True
        assert "gate1" not in circuit.gates

    def test_remove_nonexistent_gate(self, circuit):
        """测试移除不存在的门"""
        result = circuit.remove_gate("nonexistent")
        assert result is False

    @pytest.fixture
    def connected_circuit(self):
        """提供已连接的门电路fixture"""
        circuit = Circuit()
        circuit.add_gate("source", GateType.INPUT, 100, 100)
        circuit.add_gate("target", GateType.AND, 200, 200)
        circuit.add_connection("source", "target")
        return circuit

    def test_add_connection(self, connected_circuit):
        """测试添加连接"""
        assert ("source", "target") in connected_circuit.connections
        target_gate = connected_circuit.get_gate("target")
        assert "source" in target_gate.inputs

    def test_add_connection_to_input_gate(self, circuit):
        """测试连接到INPUT门"""
        circuit.add_gate("source", GateType.AND, 100, 100)
        circuit.add_gate("target", GateType.INPUT, 200, 200)

        result = circuit.add_connection("source", "target")
        assert result is False

    def test_add_duplicate_connection(self, connected_circuit):
        """测试添加重复连接"""
        result = connected_circuit.add_connection("source", "target")
        assert result is False

    def test_remove_connection(self, connected_circuit):
        """测试移除连接"""
        result = connected_circuit.remove_connection("source", "target")
        assert result is True
        assert ("source", "target") not in connected_circuit.connections

    @pytest.fixture
    def simple_circuit(self):
        """提供简单电路fixture: INPUT -> NOT -> OUTPUT"""
        circuit = Circuit()
        circuit.add_gate("input1", GateType.INPUT, 100, 100)
        circuit.add_gate("not1", GateType.NOT, 200, 100)
        circuit.add_gate("output1", GateType.OUTPUT, 300, 100)

        circuit.add_connection("input1", "not1")
        circuit.add_connection("not1", "output1")
        return circuit

    def test_simple_simulation(self, simple_circuit):
        """测试简单电路仿真"""
        # 设置输入为True
        simple_circuit.gates["input1"].output = True

        result = simple_circuit.simulate()
        assert result is True
        assert simple_circuit.gates["output1"].output is False

    def test_topological_sort(self, simple_circuit):
        """测试拓扑排序"""
        order = simple_circuit._topological_sort()
        assert len(order) == 3
        assert order[0] == "input1"  # 输入门应该在前面

    def test_circular_dependency(self):
        """测试环路检测"""
        circuit = Circuit()
        circuit.add_gate("A", GateType.AND, 100, 100)
        circuit.add_gate("B", GateType.AND, 200, 200)

        # 创建环路
        circuit.connections = [("A", "B"), ("B", "A")]
        circuit.gates["A"].inputs = ["B"]
        circuit.gates["B"].inputs = ["A"]

        order = circuit._topological_sort()
        assert order == []  # 环路应该返回空列表


class TestCircuitSimulatorGUI:
    """测试GUI功能 - pytest版本"""

    @pytest.fixture
    def app(self):
        root = tk.Tk()
        app = CircuitSimulatorGUI(root)
        yield app
        root.destroy()

    def test_initialization(self, app):
        """测试GUI初始化"""
        assert app.canvas is not None
        assert app.status_var is not None
        assert app.mode == "none"

    @pytest.mark.parametrize("gate_type", [
        GateType.AND,
        GateType.OR,
        GateType.NOT,
        GateType.XOR,
        GateType.INPUT,
        GateType.OUTPUT
    ])
    def test_select_gate_type(self, app, gate_type):
        """参数化测试选择门类型"""
        app.select_gate_type(gate_type)
        assert app.selected_gate_type == gate_type
        assert app.mode == "place"

    def test_toggle_connection_mode(self, app):
        """测试切换连接模式"""
        app.toggle_connection_mode()
        assert app.mode == "connect"

        app.toggle_connection_mode()
        assert app.mode == "none"

    def test_toggle_delete_mode(self, app):
        """测试切换删除模式"""
        app.toggle_delete_mode()
        assert app.mode == "delete"

        app.toggle_delete_mode()
        assert app.mode == "none"

    def test_find_gate_at_position(self, app):
        """测试在位置查找门"""
        app.circuit.add_gate("test_gate", GateType.AND, 100, 100)
        gate = app.find_gate_at_position(100, 100)

        assert gate is not None
        assert gate.id == "test_gate"

    def test_serialize_and_restore_gate(self, app):
        """测试门的序列化和恢复"""
        app.circuit.add_gate("test_gate", GateType.AND, 100, 100)
        gate_data = app._serialize_gate("test_gate")

        # 移除门然后恢复
        app.circuit.remove_gate("test_gate")
        app._restore_gate(gate_data)

        assert "test_gate" in app.circuit.gates
        restored_gate = app.circuit.get_gate("test_gate")
        assert restored_gate.type == GateType.AND
        assert restored_gate.x == 100
        assert restored_gate.y == 100


class TestIntegration:
    """集成测试 - pytest版本"""

    @pytest.fixture
    def app(self):
        root = tk.Tk()
        app = CircuitSimulatorGUI(root)
        yield app
        root.destroy()

    def test_complete_workflow(self, app):
        """测试完整工作流程"""
        # 1. 放置门
        app.select_gate_type(GateType.INPUT)
        app.handle_place_gate(100, 100)  # input_1

        app.select_gate_type(GateType.INPUT)
        app.handle_place_gate(100, 200)  # input_2

        app.select_gate_type(GateType.AND)
        app.handle_place_gate(200, 150)  # and_1

        app.select_gate_type(GateType.OUTPUT)
        app.handle_place_gate(300, 150)  # output_1

        # 验证门已添加
        assert "INPUT_1" in app.circuit.gates
        assert "INPUT_2" in app.circuit.gates
        assert "AND_1" in app.circuit.gates
        assert "OUTPUT_1" in app.circuit.gates

    def test_undo_workflow(self, app):
        """测试撤销工作流程"""
        initial_undo_stack_size = len(app.undo_stack)

        # 添加门
        app.select_gate_type(GateType.INPUT)
        app.handle_place_gate(100, 100)

        # 验证撤销栈增长
        assert len(app.undo_stack) == initial_undo_stack_size + 1

        # 执行撤销
        app.undo()

        # 验证门被移除
        assert "INPUT_1" not in app.circuit.gates


class TestErrorHandling:
    """错误处理测试 - pytest版本"""

    @pytest.fixture
    def app(self):
        root = tk.Tk()
        app = CircuitSimulatorGUI(root)
        yield app
        root.destroy()

    def test_invalid_connection_handling(self, app):
        """测试无效连接的错误处理"""
        app.circuit.add_gate("input1", GateType.INPUT, 100, 100)
        app.circuit.add_gate("input2", GateType.INPUT, 100, 200)

        # 尝试建立无效连接（INPUT到INPUT）
        result = app.circuit.add_connection("input1", "input2")
        assert result is False

    def test_missing_gate_handling(self, app):
        """测试缺失门的处理"""
        # 尝试获取不存在的门
        gate = app.circuit.get_gate("nonexistent")
        assert gate is None


@pytest.mark.performance
class TestPerformance:
    """性能测试 - pytest版本"""

    @pytest.fixture
    def large_circuit(self):
        circuit = Circuit()
        # 创建大规模电路
        for i in range(50):
            gate_type = GateType.AND if i % 3 == 0 else GateType.OR if i % 3 == 1 else GateType.NOT
            circuit.add_gate(f"gate_{i}", gate_type, i * 10, i * 10)

        # 添加连接（创建简单链式结构）
        for i in range(49):
            circuit.add_connection(f"gate_{i}", f"gate_{i + 1}")

        return circuit

    def test_large_circuit_performance(self, large_circuit, benchmark):
        """测试大规模电路性能"""
        result = benchmark(large_circuit.simulate)
        assert result is True


# 自定义pytest标记
def pytest_configure(config):
    config.addinivalue_line(
        "markers", "performance: mark test as performance test"
    )


# 测试数据提供器
@pytest.fixture(params=[GateType.AND, GateType.OR, GateType.NOT, GateType.XOR])
def logic_gate_type(request):
    """提供所有逻辑门类型作为测试参数"""
    return request.param


def test_all_gate_types(logic_gate_type):
    """使用fixture参数化测试所有门类型"""
    gate = Gate(f"test_{logic_gate_type.value}", logic_gate_type, 0, 0)
    assert gate.type == logic_gate_type
    assert gate.id == f"test_{logic_gate_type.value}"