"""
Renderer - 可视化渲染器
"""
from typing import Dict, List, Optional
import numpy as np


class Renderer:
    """
    3D 渲染器
    
    功能：
    - 机器人模型渲染
    - 场景可视化
    - 轨迹绘制
    - 实时状态显示
    """
    
    def __init__(self, width: int = 800, height: int = 600):
        self.width = width
        self.height = height
        self.scene_objects: List[Dict] = []
        self.camera_position = np.array([5.0, 5.0, 5.0])
        self.camera_target = np.array([0.0, 0.0, 0.0])
        
    def add_robot_visual(self, robot_id: str, position: np.ndarray, joints: Dict):
        """添加机器人可视化"""
        self.scene_objects.append({
            "type": "robot",
            "id": robot_id,
            "position": position.tolist(),
            "joints": joints
        })
    
    def add_trajectory(self, trajectory: List[np.ndarray], color: str = "blue"):
        """添加轨迹可视化"""
        self.scene_objects.append({
            "type": "trajectory",
            "points": [p.tolist() for p in trajectory],
            "color": color
        })
    
    def add_obstacle(self, position: np.ndarray, radius: float = 0.5):
        """添加障碍物可视化"""
        self.scene_objects.append({
            "type": "obstacle",
            "position": position.tolist(),
            "radius": radius
        })
    
    def render(self):
        """渲染场景"""
        print(f"🎨 Rendering scene ({len(self.scene_objects)} objects)")
        for obj in self.scene_objects:
            if obj["type"] == "robot":
                print(f"  🤖 Robot {obj['id']} at {obj['position']}")
            elif obj["type"] == "trajectory":
                print(f"  📍 Trajectory with {len(obj['points'])} points ({obj['color']})")
            elif obj["type"] == "obstacle":
                print(f"  ⚠️ Obstacle at {obj['position']} (r={obj['radius']})")
    
    def clear(self):
        """清除场景"""
        self.scene_objects.clear()
        print(f"🧹 Scene cleared")
    
    def set_camera(self, position: np.ndarray, target: np.ndarray):
        """设置相机"""
        self.camera_position = position
        self.camera_target = target
