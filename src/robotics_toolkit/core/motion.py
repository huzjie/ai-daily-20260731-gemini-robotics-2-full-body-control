"""
Motion Controller for Gemini Robotics 2
运动控制器 - 全身协调运动
"""

from typing import List, Tuple, Optional
import numpy as np
from dataclasses import dataclass
from robotics_toolkit.core.robot import Robot


@dataclass
class TrajectoryPoint:
    """轨迹点"""
    position: np.ndarray
    velocity: np.ndarray
    acceleration: np.ndarray
    time: float


class MotionController:
    """
    运动控制器
    
    功能：
    - 轨迹规划
    - 逆运动学求解
    - 碰撞检测
    - 平滑运动控制
    """
    
    def __init__(self, robot: Optional[Robot] = None):
        """
        初始化运动控制器
        
        Args:
            robot: 机器人实例
        """
        self.robot = robot
        self.control_frequency = 100.0  # Hz
        self.max_velocity = 2.0  # m/s
        self.max_acceleration = 5.0  # m/s^2
        
    def plan_trajectory(
        self,
        start: np.ndarray,
        end: np.ndarray,
        duration: float = 2.0
    ) -> List[TrajectoryPoint]:
        """
        规划从起点到终点的轨迹
        
        Args:
            start: 起始位置
            end: 目标位置
            duration: 运动时长（秒）
            
        Returns:
            轨迹点列表
        """
        num_points = int(duration * self.control_frequency)
        trajectory = []
        
        for i in range(num_points + 1):
            t = i / self.control_frequency
            # 使用五次多项式插值实现平滑运动
            s = self._smooth_step(t / duration)
            
            position = start + s * (end - start)
            velocity = np.zeros_like(position)
            acceleration = np.zeros_like(position)
            
            trajectory.append(TrajectoryPoint(
                position=position,
                velocity=velocity,
                acceleration=acceleration,
                time=t
            ))
        
        return trajectory
    
    def _smooth_step(self, t: float) -> float:
        """
        平滑阶跃函数（五次多项式）
        
        Args:
            t: 归一化时间 [0, 1]
            
        Returns:
            平滑的位置值 [0, 1]
        """
        t = np.clip(t, 0.0, 1.0)
        return t * t * t * (t * (t * 6 - 15) + 10)
    
    def inverse_kinematics(
        self,
        target_position: np.ndarray,
        current_joint_angles: np.ndarray
    ) -> np.ndarray:
        """
        逆运动学求解
        
        Args:
            target_position: 目标末端位置
            current_joint_angles: 当前关节角度
            
        Returns:
            目标关节角度
        """
        # 简化的逆运动学（实际项目中需要基于 DH 参数）
        # 这里使用雅可比矩阵的伪逆方法
        delta_position = target_position - current_joint_angles[:3]
        
        # 假设雅可比矩阵为单位矩阵（简化）
        jacobian = np.eye(3)
        delta_joints = np.linalg.pinv(jacobian) @ delta_position
        
        return current_joint_angles + delta_joints
    
    def check_collision(
        self,
        joint_angles: np.ndarray,
        obstacles: List[np.ndarray]
    ) -> bool:
        """
        碰撞检测
        
        Args:
            joint_angles: 关节角度
            obstacles: 障碍物位置列表
            
        Returns:
            是否发生碰撞
        """
        # 简化的碰撞检测（实际项目中需要精确的几何计算）
        robot_position = joint_angles[:3]
        
        for obstacle in obstacles:
            distance = np.linalg.norm(robot_position - obstacle)
            if distance < 0.5:  # 安全距离 0.5 米
                return True
        
        return False
    
    def execute_trajectory(
        self,
        trajectory: List[TrajectoryPoint],
        obstacles: Optional[List[np.ndarray]] = None
    ) -> bool:
        """
        执行轨迹
        
        Args:
            trajectory: 轨迹点列表
            obstacles: 障碍物列表
            
        Returns:
            是否成功执行
        """
        if self.robot is None:
            raise RuntimeError("No robot assigned to controller")
        
        print(f"🎯 Executing trajectory with {len(trajectory)} points")
        
        for i, point in enumerate(trajectory):
            # 碰撞检测
            if obstacles and self.check_collision(point.position, obstacles):
                print(f"⚠️ Collision detected at point {i}, stopping")
                return False
            
            # 更新机器人位置
            self.robot.position = point.position
            
            if i % 100 == 0:
                print(f"  Progress: {i}/{len(trajectory)} points")
        
        print(f"✅ Trajectory execution completed")
        return True
    
    def control_full_body(self, target_position: Tuple[float, float, float]):
        """
        全身控制 - 便捷方法
        
        Args:
            target_position: 目标位置
        """
        if self.robot is None:
            raise RuntimeError("No robot assigned to controller")
        
        start = self.robot.position.copy()
        end = np.array(target_position)
        
        trajectory = self.plan_trajectory(start, end)
        self.execute_trajectory(trajectory)
    
    def set_control_frequency(self, frequency: float):
        """设置控制频率"""
        self.control_frequency = max(10.0, min(1000.0, frequency))
        print(f"✅ Control frequency set to {self.control_frequency} Hz")
