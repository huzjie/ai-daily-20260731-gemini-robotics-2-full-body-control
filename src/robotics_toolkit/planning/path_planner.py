"""
Path Planner - 路径规划
"""
from typing import List, Tuple, Optional
import numpy as np
from dataclasses import dataclass


@dataclass
class PathNode:
    """路径节点"""
    position: np.ndarray
    cost: float = 0.0
    parent: Optional['PathNode'] = None


class PathPlanner:
    """
    路径规划器
    
    支持：
    - A* 路径规划
    - RRT 快速随机树
    - 碰撞检测与避障
    - 路径平滑化
    """
    
    def __init__(self, grid_size: Tuple[int, int] = (100, 100)):
        self.grid_size = grid_size
        self.obstacles: List[np.ndarray] = []
        self.resolution = 0.1  # 米/格
    
    def add_obstacle(self, position: np.ndarray, radius: float = 0.5):
        """添加障碍物"""
        self.obstacles.append({"position": position, "radius": radius})
    
    def plan_path(
        self,
        start: Tuple[float, float],
        goal: Tuple[float, float],
        algorithm: str = "astar"
    ) -> List[np.ndarray]:
        """
        规划路径
        
        Args:
            start: 起始位置 (x, y)
            goal: 目标位置 (x, y)
            algorithm: 规划算法 ("astar", "rrt")
            
        Returns:
            路径点列表
        """
        print(f"🗺️ Planning path from {start} to {goal} using {algorithm}")
        
        if algorithm == "astar":
            path = self._astar(start, goal)
        elif algorithm == "rrt":
            path = self._rrt(start, goal)
        else:
            raise ValueError(f"Unknown algorithm: {algorithm}")
        
        if path:
            # 路径平滑化
            path = self._smooth_path(path)
            print(f"  ✅ Path found with {len(path)} waypoints")
        else:
            print(f"  ❌ No path found")
        
        return path
    
    def _astar(self, start: Tuple[float, float], goal: Tuple[float, float]) -> List[np.ndarray]:
        """A* 路径规划算法"""
        start_node = PathNode(position=np.array(start))
        goal_node = PathNode(position=np.array(goal))
        
        open_set = [start_node]
        closed_set = []
        
        max_iterations = 10000
        iteration = 0
        
        while open_set and iteration < max_iterations:
            iteration += 1
            
            # 选择代价最小的节点
            current = min(open_set, key=lambda n: n.cost)
            open_set.remove(current)
            closed_set.append(current)
            
            # 检查是否到达目标
            if np.linalg.norm(current.position - goal_node.position) < 0.2:
                # 回溯路径
                path = []
                node = current
                while node:
                    path.append(node.position.copy())
                    node = node.parent
                return list(reversed(path))
            
            # 扩展邻居节点
            for dx in [-0.1, 0, 0.1]:
                for dy in [-0.1, 0, 0.1]:
                    if dx == 0 and dy == 0:
                        continue
                    
                    new_pos = current.position + np.array([dx, dy])
                    
                    # 检查碰撞
                    if self._check_collision(new_pos):
                        continue
                    
                    new_node = PathNode(
                        position=new_pos,
                        cost=current.cost + np.linalg.norm(np.array([dx, dy])),
                        parent=current
                    )
                    
                    # 检查是否已在 closed_set 中
                    if any(np.linalg.norm(n.position - new_pos) < 0.05 for n in closed_set):
                        continue
                    
                    open_set.append(new_node)
        
        return []
    
    def _rrt(self, start: Tuple[float, float], goal: Tuple[float, float]) -> List[np.ndarray]:
        """RRT 快速随机树算法"""
        start_pos = np.array(start)
        goal_pos = np.array(goal)
        
        tree = [PathNode(position=start_pos)]
        step_size = 0.2
        max_iterations = 5000
        
        for _ in range(max_iterations):
            # 随机采样
            random_pos = np.array([
                np.random.uniform(0, self.grid_size[0] * self.resolution),
                np.random.uniform(0, self.grid_size[1] * self.resolution)
            ])
            
            # 找最近节点
            nearest = min(tree, key=lambda n: np.linalg.norm(n.position - random_pos))
            
            # 向随机点扩展
            direction = random_pos - nearest.position
            direction = direction / np.linalg.norm(direction)
            new_pos = nearest.position + direction * step_size
            
            # 碰撞检测
            if self._check_collision(new_pos):
                continue
            
            new_node = PathNode(position=new_pos, parent=nearest)
            tree.append(new_node)
            
            # 检查是否到达目标
            if np.linalg.norm(new_pos - goal_pos) < 0.3:
                goal_node = PathNode(position=goal_pos, parent=new_node)
                tree.append(goal_node)
                
                # 回溯路径
                path = []
                node = goal_node
                while node:
                    path.append(node.position.copy())
                    node = node.parent
                return list(reversed(path))
        
        return []
    
    def _check_collision(self, position: np.ndarray) -> bool:
        """碰撞检测"""
        for obs in self.obstacles:
            if np.linalg.norm(position - obs["position"]) < obs["radius"]:
                return True
        return False
    
    def _smooth_path(self, path: List[np.ndarray]) -> List[np.ndarray]:
        """路径平滑化"""
        if len(path) <= 2:
            return path
        
        smoothed = [path[0]]
        
        for i in range(1, len(path) - 1):
            # 简单移动平均
            prev_point = path[i - 1]
            curr_point = path[i]
            next_point = path[i + 1]
            smoothed_point = (prev_point + 2 * curr_point + next_point) / 4
            smoothed.append(smoothed_point)
        
        smoothed.append(path[-1])
        return smoothed
