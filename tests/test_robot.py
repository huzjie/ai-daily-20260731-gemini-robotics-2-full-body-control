"""
Test Robot class
"""
import pytest
import numpy as np
from robotics_toolkit.core.robot import Robot, RobotState, RobotConfig


class TestRobot:
    """机器人类测试"""
    
    def test_robot_initialization(self):
        """测试机器人初始化"""
        robot = Robot(name="TestBot", model="gemini_robotics_2")
        assert robot.config.name == "TestBot"
        assert robot.config.model == "gemini_robotics_2"
        assert robot.state == RobotState.DISCONNECTED
    
    def test_robot_connect(self):
        """测试机器人连接"""
        robot = Robot(name="TestBot")
        result = robot.connect()
        assert result is True
        assert robot.state == RobotState.IDLE
    
    def test_robot_disconnect(self):
        """测试机器人断开连接"""
        robot = Robot(name="TestBot")
        robot.connect()
        robot.disconnect()
        assert robot.state == RobotState.DISCONNECTED
    
    def test_robot_move_to(self):
        """测试机器人移动"""
        robot = Robot(name="TestBot")
        robot.connect()
        robot.move_to((10, 5, 0), speed=0.5)
        np.testing.assert_array_equal(robot.position, np.array([10, 5, 0]))
    
    def test_robot_move_when_disconnected(self):
        """测试断开连接时移动应抛出异常"""
        robot = Robot(name="TestBot")
        with pytest.raises(RuntimeError, match="disconnected"):
            robot.move_to((10, 5, 0))
    
    def test_robot_grasp(self):
        """测试抓取功能"""
        robot = Robot(name="TestBot")
        robot.connect()
        result = robot.grasp("object_1")
        assert result is True
        assert robot.state == RobotState.IDLE
    
    def test_robot_get_state(self):
        """测试获取机器人状态"""
        robot = Robot(name="TestBot")
        robot.connect()
        state = robot.get_state()
        assert state["name"] == "TestBot"
        assert state["state"] == "idle"
        assert isinstance(state["position"], list)
    
    def test_robot_joint_initialization(self):
        """测试关节初始化"""
        robot = Robot(name="TestBot")
        assert len(robot.joints) > 0
        assert "head_pan" in robot.joints
        assert "left_shoulder_pitch" in robot.joints
    
    def test_robot_set_joint_position(self):
        """测试设置关节位置"""
        robot = Robot(name="TestBot")
        robot.set_joint_position("head_pan", 1.5)
        assert robot.joints["head_pan"].position == 1.5
    
    def test_robot_set_invalid_joint(self):
        """测试设置无效关节"""
        robot = Robot(name="TestBot")
        with pytest.raises(ValueError, match="Unknown joint"):
            robot.set_joint_position("invalid_joint", 1.0)
    
    def test_robot_full_body_control(self):
        """测试全身控制"""
        robot = Robot(name="TestBot")
        robot.connect()
        robot.control_full_body(target_position=(5, 3, 0))
        np.testing.assert_array_equal(robot.position, np.array([5, 3, 0]))
    
    def test_robot_repr(self):
        """测试机器人字符串表示"""
        robot = Robot(name="TestBot")
        repr_str = repr(robot)
        assert "TestBot" in repr_str
        assert "gemini_robotics_2" in repr_str
