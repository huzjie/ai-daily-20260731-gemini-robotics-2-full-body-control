"""
Test Multi-Robot Coordinator
"""
import pytest
import numpy as np
from robotics_toolkit.core.coordination import MultiRobotCoordinator


class TestMultiRobotCoordinator:
    """多机器人协调器测试"""
    
    def test_initialization(self):
        """测试初始化"""
        coordinator = MultiRobotCoordinator()
        assert len(coordinator.robots) == 0
    
    def test_add_robot(self):
        """测试添加机器人"""
        coordinator = MultiRobotCoordinator()
        coordinator.add_robot("robot_1")
        assert "robot_1" in coordinator.robots
    
    def test_remove_robot(self):
        """测试移除机器人"""
        coordinator = MultiRobotCoordinator()
        coordinator.add_robot("robot_1")
        coordinator.remove_robot("robot_1")
        assert "robot_1" not in coordinator.robots
    
    def test_coordinate_pick_and_place(self):
        """测试拾取放置任务协调"""
        coordinator = MultiRobotCoordinator()
        coordinator.add_robot("robot_1")
        coordinator.add_robot("robot_2")
        
        # 应该不抛出异常
        coordinator.coordinate_task("pick_and_place")
    
    def test_coordinate_patrol(self):
        """测试巡逻任务协调"""
        coordinator = MultiRobotCoordinator()
        coordinator.add_robot("robot_1")
        coordinator.add_robot("robot_2")
        
        coordinator.coordinate_task("patrol")
    
    def test_check_conflicts_no_conflict(self):
        """测试无冲突检测"""
        coordinator = MultiRobotCoordinator()
        coordinator.add_robot("robot_1")
        coordinator.add_robot("robot_2")
        
        # 机器人在原点，距离为0，会有冲突
        # 移动一个机器人
        coordinator.robots["robot_2"].position = np.array([10.0, 0.0, 0.0])
        
        conflicts = coordinator.check_conflicts()
        assert len(conflicts) == 0
    
    def test_check_conflicts_with_conflict(self):
        """测试有冲突检测"""
        coordinator = MultiRobotCoordinator()
        coordinator.add_robot("robot_1")
        coordinator.add_robot("robot_2")
        
        # 两个机器人都在原点，距离为0
        conflicts = coordinator.check_conflicts()
        assert len(conflicts) > 0
    
    def test_get_status(self):
        """测试获取状态"""
        coordinator = MultiRobotCoordinator()
        coordinator.add_robot("robot_1")
        
        status = coordinator.get_status()
        assert status["num_robots"] == 1
        assert "robot_1" in status["robots"]
    
    def test_balance_load(self):
        """测试负载均衡"""
        coordinator = MultiRobotCoordinator()
        coordinator.add_robot("robot_1")
        coordinator.add_robot("robot_2")
        
        # 应该不抛出异常
        coordinator.balance_load()
