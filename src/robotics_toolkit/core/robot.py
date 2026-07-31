"""
Robot base class for Gemini Robotics 2
机器人基础类
"""

from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field
import numpy as np
from enum import Enum


class RobotState(Enum):
    """机器人状态枚举"""
    IDLE = "idle"
    MOVING = "moving"
    GRASPING = "grasping"
    ERROR = "error"
    DISCONNECTED = "disconnected"


@dataclass
class JointState:
    """关节状态"""
    name: str
    position: float  # radians
    velocity: float  # rad/s
    torque: float  # Nm
    temperature: float  # Celsius


@dataclass
class RobotConfig:
    """机器人配置"""
    name: str
    model: str = "gemini_robotics_2"
    num_joints: int = 32
    max_payload: float = 10.0  # kg
    max_speed: float = 2.0  # m/s
    workspace_radius: float = 1.5  # meters


class Robot:
    """
    机器人控制基类
    
    支持全身控制，包括：
    - 头部、躯干、手臂、腿部
    - 关节级别精确控制
    - 全身协调运动
    """
    
    def __init__(self, name: str, model: str = "gemini_robotics_2"):
        """
        初始化机器人
        
        Args:
            name: 机器人名称
            model: 机器人型号
        """
        self.config = RobotConfig(name=name, model=model)
        self.state = RobotState.DISCONNECTED
        self.joints: Dict[str, JointState] = {}
        self.position = np.zeros(3)  # x, y, z
        self.orientation = np.zeros(3)  # roll, pitch, yaw
        
        # 初始化关节
        self._initialize_joints()
        
    def _initialize_joints(self):
        """初始化所有关节"""
        joint_names = [
            "head_pan", "head_tilt",
            "torso_yaw", "torso_pitch", "torso_roll",
            "left_shoulder_pitch", "left_shoulder_roll", "left_shoulder_yaw",
            "left_elbow", "left_wrist_pitch", "left_wrist_roll",
            "right_shoulder_pitch", "right_shoulder_roll", "right_shoulder_yaw",
            "right_elbow", "right_wrist_pitch", "right_wrist_roll",
            "left_hip_yaw", "left_hip_roll", "left_hip_pitch",
            "left_knee", "left_ankle_pitch", "left_ankle_roll",
            "right_hip_yaw", "right_hip_roll", "right_hip_pitch",
            "right_knee", "right_ankle_pitch", "right_ankle_roll",
            "left_gripper", "right_gripper"
        ]
        
        for joint_name in joint_names[:self.config.num_joints]:
            self.joints[joint_name] = JointState(
                name=joint_name,
                position=0.0,
                velocity=0.0,
                torque=0.0,
                temperature=25.0
            )
    
    def connect(self) -> bool:
        """连接到机器人"""
        print(f"🔗 Connecting to robot: {self.config.name}")
        self.state = RobotState.IDLE
        print(f"✅ Connected to {self.config.name} (Model: {self.config.model})")
        return True
    
    def disconnect(self):
        """断开连接"""
        self.state = RobotState.DISCONNECTED
        print(f"🔌 Disconnected from {self.config.name}")
    
    def get_state(self) -> Dict:
        """获取机器人当前状态"""
        return {
            "name": self.config.name,
            "state": self.state.value,
            "position": self.position.tolist(),
            "orientation": self.orientation.tolist(),
            "joints": {name: joint.position for name, joint in self.joints.items()}
        }
    
    def move_to(self, position: Tuple[float, float, float], speed: float = 0.5):
        """
        移动到指定位置
        
        Args:
            position: 目标位置 (x, y, z)
            speed: 移动速度 (0.0-1.0)
        """
        if self.state == RobotState.DISCONNECTED:
            raise RuntimeError("Robot is disconnected")
        
        self.state = RobotState.MOVING
        print(f"🤖 Moving to position {position} at speed {speed}")
        
        # 模拟移动过程
        self.position = np.array(position)
        self.state = RobotState.IDLE
        print(f"✅ Reached position {position}")
    
    def control_full_body(
        self,
        target_position: Tuple[float, float, float],
        avoid_obstacles: bool = True,
        speed: float = 0.5
    ):
        """
        全身控制 - 从头到脚的协调运动
        
        Args:
            target_position: 目标位置
            avoid_obstacles: 是否避障
            speed: 移动速度
        """
        if self.state == RobotState.DISCONNECTED:
            raise RuntimeError("Robot is disconnected")
        
        print(f"🦾 Executing full-body control to {target_position}")
        print(f"   - Obstacle avoidance: {avoid_obstacles}")
        print(f"   - Speed: {speed}")
        
        # 模拟全身协调控制
        self.move_to(target_position, speed)
        print(f"✅ Full-body control completed")
    
    def grasp(self, object_id: str) -> bool:
        """抓取物体"""
        print(f"🤏 Grasping object: {object_id}")
        self.state = RobotState.GRASPING
        # 模拟抓取
        self.state = RobotState.IDLE
        print(f"✅ Successfully grasped {object_id}")
        return True
    
    def release(self):
        """释放物体"""
        print(f"🖐️ Releasing object")
        self.state = RobotState.IDLE
    
    def get_joint_state(self, joint_name: str) -> Optional[JointState]:
        """获取指定关节状态"""
        return self.joints.get(joint_name)
    
    def set_joint_position(self, joint_name: str, position: float):
        """设置关节位置"""
        if joint_name in self.joints:
            self.joints[joint_name].position = position
            print(f"✅ Set {joint_name} to {position:.2f} rad")
        else:
            raise ValueError(f"Unknown joint: {joint_name}")
    
    def __repr__(self) -> str:
        return f"Robot(name={self.config.name}, model={self.config.model}, state={self.state.value})"
