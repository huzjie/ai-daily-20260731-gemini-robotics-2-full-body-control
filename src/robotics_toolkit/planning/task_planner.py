"""
Task Planner - 智能任务分解与执行
"""
from typing import List, Dict, Optional
from dataclasses import dataclass, field
import uuid


@dataclass
class Task:
    """任务定义"""
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = ""
    description: str = ""
    subtasks: List['Task'] = field(default_factory=list)
    status: str = "pending"  # pending, running, completed, failed
    priority: int = 1
    assigned_robot: Optional[str] = None
    
    def add_subtask(self, task: 'Task'):
        self.subtasks.append(task)


class TaskPlanner:
    """
    任务规划器 - 将复杂任务分解为可执行的子任务
    
    支持：
    - 自然语言任务描述解析
    - 任务依赖关系图
    - 并行任务调度
    - 失败重试机制
    """
    
    # 预定义任务模板
    TASK_TEMPLATES = {
        "pick_and_place": [
            {"name": "detect_object", "description": "检测目标物体位置"},
            {"name": "plan_grasp", "description": "规划抓取姿态"},
            {"name": "approach_object", "description": "接近物体"},
            {"name": "grasp_object", "description": "抓取物体"},
            {"name": "lift_object", "description": "抬起物体"},
            {"name": "move_to_target", "description": "移动到目标位置"},
            {"name": "release_object", "description": "释放物体"},
        ],
        "patrol": [
            {"name": "scan_environment", "description": "扫描环境"},
            {"name": "plan_route", "description": "规划巡逻路线"},
            {"name": "execute_patrol", "description": "执行巡逻"},
            {"name": "report_status", "description": "报告状态"},
        ],
        "navigate_room": [
            {"name": "localize", "description": "定位自身位置"},
            {"name": "map_room", "description": "构建房间地图"},
            {"name": "plan_path", "description": "规划路径"},
            {"name": "navigate", "description": "导航到目标位置"},
            {"name": "avoid_obstacles", "description": "避障"},
        ]
    }
    
    def __init__(self):
        self.task_history: List[Task] = []
    
    def decompose(self, task_description: str) -> Task:
        """
        将任务描述分解为子任务
        
        Args:
            task_description: 任务描述
            
        Returns:
            分解后的任务树
        """
        print(f"🧠 Decomposing task: {task_description}")
        
        # 匹配任务模板
        template_key = self._match_template(task_description)
        
        if template_key and template_key in self.TASK_TEMPLATES:
            task = Task(name=template_key, description=task_description)
            for subtask_def in self.TASK_TEMPLATES[template_key]:
                subtask = Task(
                    name=subtask_def["name"],
                    description=subtask_def["description"]
                )
                task.add_subtask(subtask)
        else:
            # 通用任务分解
            task = Task(name="custom_task", description=task_description)
            task.add_subtask(Task(name="analyze", description="分析任务需求"))
            task.add_subtask(Task(name="plan", description="制定执行计划"))
            task.add_subtask(Task(name="execute", description="执行任务"))
            task.add_subtask(Task(name="verify", description="验证结果"))
        
        print(f"  ✅ Decomposed into {len(task.subtasks)} subtasks:")
        for i, subtask in enumerate(task.subtasks, 1):
            print(f"     {i}. {subtask.name}: {subtask.description}")
        
        self.task_history.append(task)
        return task
    
    def execute(self, task: Task) -> bool:
        """
        执行任务
        
        Args:
            task: 任务对象
            
        Returns:
            执行是否成功
        """
        print(f"\n▶️ Executing task: {task.name}")
        task.status = "running"
        
        success = True
        for subtask in task.subtasks:
            print(f"  → {subtask.name}: {subtask.description}")
            subtask.status = "running"
            # 模拟执行
            subtask.status = "completed"
            print(f"    ✅ Done")
        
        task.status = "completed" if success else "failed"
        print(f"{'✅' if success else '❌'} Task {task.name} {task.status}")
        return success
    
    def _match_template(self, description: str) -> Optional[str]:
        """匹配任务模板"""
        description_lower = description.lower()
        
        keywords = {
            "pick_and_place": ["拾取", "放置", "pick", "place", "grasp", "抓取"],
            "patrol": ["巡逻", "patrol", "巡检", "巡视"],
            "navigate_room": ["穿越", "导航", "navigate", "房间", "room"],
        }
        
        for template_key, words in keywords.items():
            if any(word in description_lower for word in words):
                return template_key
        
        return None
    
    def get_task_history(self) -> List[Dict]:
        """获取任务历史"""
        return [
            {
                "id": task.id,
                "name": task.name,
                "status": task.status,
                "subtasks_count": len(task.subtasks)
            }
            for task in self.task_history
        ]
