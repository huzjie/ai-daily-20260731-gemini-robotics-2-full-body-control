"""
Test Motion Controller
"""
import pytest
import numpy as np
from robotics_toolkit.core.motion import MotionController
from robotics_toolkit.core.robot import Robot


class TestMotionController:
    """运动控制器测试"""
    
    def test_initialization(self):
        """测试初始化"""
        controller = MotionController()
        assert controller.control_frequency == 100.0
        assert controller.max_velocity == 2.0
    
    def test_trajectory_planning(self):
        """测试轨迹规划"""
        controller = MotionController()
        start = np.array([0.0, 0.0, 0.0])
        end = np.array([1.0, 1.0, 1.0])
        
        trajectory = controller.plan_trajectory(start, end, duration=1.0)
        
        assert len(trajectory) > 0
        # 起点应该接近 start
        np.testing.assert_array_almost_equal(trajectory[0].position, start, decimal=1)
        # 终点应该接近 end
        np.testing.assert_array_almost_equal(trajectory[-1].position, end, decimal=1)
    
    def test_smooth_step(self):
        """测试平滑阶跃函数"""
        controller = MotionController()
        
        # 边界值测试
        assert controller._smooth_step(0.0) == 0.0
        assert controller._smooth_step(1.0) == 1.0
        
        # 中间值应该在 0 和 1 之间
        mid_value = controller._smooth_step(0.5)
        assert 0.0 <= mid_value <= 1.0
    
    def test_collision_detection_no_collision(self):
        """测试无碰撞检测"""
        controller = MotionController()
        joint_angles = np.array([0.0, 0.0, 0.0])
        obstacles = [np.array([10.0, 10.0, 10.0])]
        
        has_collision = controller.check_collision(joint_angles, obstacles)
        assert has_collision is False
    
    def test_collision_detection_with_collision(self):
        """测试有碰撞检测"""
        controller = MotionController()
        joint_angles = np.array([0.0, 0.0, 0.0])
        obstacles = [np.array([0.1, 0.1, 0.1])]
        
        has_collision = controller.check_collision(joint_angles, obstacles)
        assert has_collision is True
    
    def test_execute_trajectory_without_robot(self):
        """测试无机器人时执行轨迹"""
        controller = MotionController()
        trajectory = controller.plan_trajectory(
            np.array([0, 0, 0]),
            np.array([1, 1, 1])
        )
        
        with pytest.raises(RuntimeError, match="No robot"):
            controller.execute_trajectory(trajectory)
    
    def test_execute_trajectory_with_robot(self):
        """测试有机器人时执行轨迹"""
        robot = Robot(name="TestBot")
        robot.connect()
        controller = MotionController(robot=robot)
        
        trajectory = controller.plan_trajectory(
            np.array([0, 0, 0]),
            np.array([1, 1, 1]),
            duration=0.1
        )
        
        result = controller.execute_trajectory(trajectory)
        assert result is True
    
    def test_set_control_frequency(self):
        """测试设置控制频率"""
        controller = MotionController()
        controller.set_control_frequency(200.0)
        assert controller.control_frequency == 200.0
    
    def test_set_control_frequency_clamping(self):
        """测试控制频率限制"""
        controller = MotionController()
        controller.set_control_frequency(5000.0)
        assert controller.control_frequency == 1000.0
        
        controller.set_control_frequency(1.0)
        assert controller.control_frequency == 10.0
    
    def test_full_body_control(self):
        """测试全身控制"""
        robot = Robot(name="TestBot")
        robot.connect()
        controller = MotionController(robot=robot)
        
        controller.control_full_body((5.0, 3.0, 0.0))
        # 机器人位置应该已更新
        assert robot.position is not None
