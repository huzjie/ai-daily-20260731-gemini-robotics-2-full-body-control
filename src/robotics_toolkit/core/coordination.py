"""
Multi-Robot Coordination System
多机器人协同系统
"""

from typing import Dict, List, Optional
from dataclasses import dataclass
import numpy as np
from robotics_toolkit.core.robot import Robot


@dataclass
class RobotAssignment:
    """机器人任务分配"""
    robot_id: str
    task: str
    priority: int = 1
    start_time: float = 0.0


class MultiRobotCoordinator:
    """
    多机器人协同协调器
    
    功能：
    - 任务分配与调度
    - 冲突避免
    - 协同路径规划
    - 负载均衡
    """
    
    def __init__(self):
        """初始化协调器"""
        self.robots: Dict[str, Robot] = {}
        self.assignments: List[RobotAssignment] = []
        self.coordination_frequency = 50.0  # Hz
        
    def add_robot(self, robot_id: str, model: str = "gemini_robotics_2"):
        """
        添加机器人到协调系统
        
        Args:
            robot_id: 机器人 ID
            model: 机器人型号
        """
        robot = Robot(name=robot_id, model=model)
        self.robots[robot_id] = robot
        print(f"✅ Added robot {robot_id} to coordination system")
    
    def remove_robot(self, robot_id: str):
        """移除机器人"""
        if robot_id in self.robots:
            del self.robots[robot_id]
            print(f"🗑️ Removed robot {robot_id}")
    
    def coordinate_task(self, task: str, **kwargs):
        """
        协调执行任务
        
        Args:
            task: 任务名称
            **kwargs: 任务参数
        """
        print(f"🤝 Coordinating task: {task}")
        print(f"   Available robots: {list(self.robots.keys())}")
        
        # 任务分解与分配
        assignments = self._assign_tasks(task, **kwargs)
        
        # 执行协同任务
        self._execute_coordinated_tasks(assignments)
        
        print(f"✅ Task coordination completed")
    
    def _assign_tasks(self, task: str, **kwargs) -> List[RobotAssignment]:
        """
        任务分配算法
        
        Args:
            task: 任务名称
            **kwargs: 任务参数
            
        Returns:
            任务分配列表
        """
        assignments = []
        
        # 简单的任务分配策略
        robot_ids = list(self.robots.keys())
        
        if task == "pick_and_place":
            # 拾取和放置任务分配
            if len(robot_ids) >= 2:
                assignments.append(RobotAssignment(
                    robot_id=robot_ids[0],
                    task="pick",
                    priority=2
                ))
                assignments.append(RobotAssignment(
                    robot_id=robot_ids[1],
                    task="place",
                    priority=1
                ))
        elif task == "patrol":
            # 巡逻任务 - 所有机器人参与
            for i, robot_id in enumerate(robot_ids):
                assignments.append(RobotAssignment(
                    robot_id=robot_id,
                    task=f"patrol_zone_{i}",
                    priority=1
                ))
        else:
            # 默认分配给第一个机器人
            if robot_ids:
                assignments.append(RobotAssignment(
                    robot_id=robot_ids[0],
                    task=task,
                    priority=1
                ))
        
        return assignments
    
    def _execute_coordinated_tasks(self, assignments: List[RobotAssignment]):
        """
        执行协同任务
        
        Args:
            assignments: 任务分配列表
        """
        # 按优先级排序
        assignments.sort(key=lambda x: x.priority, reverse=True)
        
        for assignment in assignments:
            if assignment.robot_id in self.robots:
                robot = self.robots[assignment.robot_id]
                print(f"  🤖 {assignment.robot_id}: {assignment.task}")
                
                # 模拟任务执行
                robot.state.value = "moving"
                robot.state.value = "idle"
    
    def check_conflicts(self) -> List[str]:
        """
        检查机器人之间的潜在冲突
        
        Returns:
            冲突列表
        """
        conflicts = []
        robot_ids = list(self.robots.keys())
        
        for i in range(len(robot_ids)):
            for j in range(i + 1, len(robot_ids)):
                robot1 = self.robots[robot_ids[i]]
                robot2 = self.robots[robot_ids[j]]
                
                distance = np.linalg.norm(robot1.position - robot2.position)
                if distance < 0.5:  # 安全距离
                    conflicts.append(
                        f"Collision risk between {robot_ids[i]} and {robot_ids[j]}"
                    )
        
        return conflicts
    
    def get_status(self) -> Dict:
        """获取协调系统状态"""
        return {
            "num_robots": len(self.robots),
            "robots": {
                robot_id: {
                    "state": robot.state.value,
                    "position": robot.position.tolist()
                }
                for robot_id, robot in self.robots.items()
            },
            "pending_tasks": len(self.assignments)
        }
    
    def balance_load(self):
        """负载均衡"""
        print("⚖️ Balancing workload across robots")
        # 简单的负载均衡策略
        robot_ids = list(self.robots.keys())
        num_tasks = len(self.assignments)
        
        if num_tasks > 0 and len(robot_ids) > 0:
            tasks_per_robot = num_tasks // len(robot_ids)
            print(f"  Tasks per robot: {tasks_per_robot}")
