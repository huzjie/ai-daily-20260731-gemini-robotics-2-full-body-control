"""
Simulation Environment - 机器人仿真环境
"""
from typing import Dict, List, Optional
import numpy as np
from dataclasses import dataclass
import time


@dataclass
class SimulationConfig:
    """仿真配置"""
    gravity: float = 9.81  # m/s^2
    time_step: float = 0.001  # seconds
    real_time_factor: float = 1.0
    max_simulation_time: float = 60.0  # seconds


class SimulationEnvironment:
    """
    机器人仿真环境
    
    功能：
    - 加载机器人模型
    - 物理引擎集成
    - 传感器数据模拟
    - 实时可视化
    """
    
    def __init__(self, config: Optional[SimulationConfig] = None):
        self.config = config or SimulationConfig()
        self.robots: Dict[str, any] = {}
        self.running = False
        self.simulation_time = 0.0
        self.observations: List[Dict] = []
        
    def load_robot(self, robot_id: str, model: str = "apollo"):
        """
        加载机器人模型到仿真环境
        
        Args:
            robot_id: 机器人 ID
            model: 机器人模型名称
        """
        from robotics_toolkit.core.robot import Robot
        robot = Robot(name=robot_id, model="gemini_robotics_2")
        robot.connect()
        self.robots[robot_id] = robot
        print(f"✅ Loaded robot {robot_id} (model: {model}) into simulation")
    
    def start(self):
        """启动仿真"""
        print(f"🚀 Starting simulation...")
        self.running = True
        self.simulation_time = 0.0
        print(f"   Gravity: {self.config.gravity} m/s²")
        print(f"   Time step: {self.config.time_step}s")
        print(f"   Max time: {self.config.max_simulation_time}s")
        
        while self.running and self.simulation_time < self.config.max_simulation_time:
            self._step()
        
        print(f"✅ Simulation completed at t={self.simulation_time:.2f}s")
    
    def _step(self):
        """执行一个仿真步"""
        self.simulation_time += self.config.time_step
        
        # 记录观测数据
        if int(self.simulation_time * 100) % 10 == 0:
            observation = {
                "time": self.simulation_time,
                "robots": {
                    rid: {
                        "position": r.position.tolist(),
                        "state": r.state.value
                    }
                    for rid, r in self.robots.items()
                }
            }
            self.observations.append(observation)
    
    def stop(self):
        """停止仿真"""
        self.running = False
        print(f"🛑 Simulation stopped at t={self.simulation_time:.2f}s")
    
    def reset(self):
        """重置仿真环境"""
        self.stop()
        self.simulation_time = 0.0
        self.observations.clear()
        for robot in self.robots.values():
            robot.position = np.zeros(3)
        print(f"🔄 Simulation environment reset")
    
    def get_observations(self) -> List[Dict]:
        """获取仿真观测数据"""
        return self.observations
    
    def render(self):
        """渲染仿真场景（文本模式）"""
        print(f"\n{'='*50}")
        print(f"Simulation State at t={self.simulation_time:.2f}s")
        print(f"{'='*50}")
        for rid, robot in self.robots.items():
            print(f"  🤖 {rid}: pos={robot.position.tolist()}, state={robot.state.value}")
        print(f"{'='*50}\n")
