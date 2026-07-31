"""
Physics Engine - 物理引擎
"""
from typing import List, Dict
import numpy as np
from dataclasses import dataclass


@dataclass
class RigidBody:
    """刚体定义"""
    id: str
    mass: float  # kg
    position: np.ndarray
    velocity: np.ndarray = np.zeros(3)
    acceleration: np.ndarray = np.zeros(3)


class PhysicsEngine:
    """
    物理引擎
    
    功能：
    - 刚体动力学模拟
    - 碰撞检测与响应
    - 重力计算
    - 摩擦力模拟
    """
    
    def __init__(self, gravity: float = 9.81):
        self.gravity = gravity
        self.bodies: Dict[str, RigidBody] = {}
        self.time_step = 0.001
        
    def add_body(self, body: RigidBody):
        """添加刚体"""
        self.bodies[body.id] = body
    
    def remove_body(self, body_id: str):
        """移除刚体"""
        if body_id in self.bodies:
            del self.bodies[body_id]
    
    def step(self):
        """执行一步物理模拟"""
        for body in self.bodies.values():
            # 应用重力
            body.acceleration[2] -= self.gravity
            
            # 更新速度和位置（欧拉积分）
            body.velocity += body.acceleration * self.time_step
            body.position += body.velocity * self.time_step
            
            # 地面碰撞
            if body.position[2] < 0:
                body.position[2] = 0
                body.velocity[2] = -body.velocity[2] * 0.5  # 反弹系数 0.5
            
            # 重置加速度
            body.acceleration = np.zeros(3)
    
    def check_collisions(self) -> List[tuple]:
        """检测碰撞"""
        collisions = []
        body_list = list(self.bodies.values())
        
        for i in range(len(body_list)):
            for j in range(i + 1, len(body_list)):
                b1 = body_list[i]
                b2 = body_list[j]
                
                distance = np.linalg.norm(b1.position - b2.position)
                if distance < 0.5:  # 简化碰撞阈值
                    collisions.append((b1.id, b2.id))
        
        return collisions
    
    def get_state(self) -> Dict:
        """获取物理引擎状态"""
        return {
            "bodies": {
                bid: {
                    "position": b.position.tolist(),
                    "velocity": b.velocity.tolist()
                }
                for bid, b in self.bodies.items()
            },
            "gravity": self.gravity,
            "time_step": self.time_step
        }
