"""
Test Task Planner
"""
import pytest
from robotics_toolkit.planning.task_planner import TaskPlanner, Task


class TestTaskPlanner:
    """任务规划器测试"""
    
    def test_initialization(self):
        """测试初始化"""
        planner = TaskPlanner()
        assert len(planner.task_history) == 0
    
    def test_decompose_pick_and_place(self):
        """测试拾取放置任务分解"""
        planner = TaskPlanner()
        task = planner.decompose("拾取物体并放置到桌子上")
        
        assert task.name == "pick_and_place"
        assert len(task.subtasks) > 0
        assert any("detect" in st.name for st in task.subtasks)
        assert any("grasp" in st.name for st in task.subtasks)
    
    def test_decompose_patrol(self):
        """测试巡逻任务分解"""
        planner = TaskPlanner()
        task = planner.decompose("执行巡逻任务")
        
        assert task.name == "patrol"
        assert len(task.subtasks) > 0
    
    def test_decompose_navigate(self):
        """测试导航任务分解"""
        planner = TaskPlanner()
        task = planner.decompose("穿越房间到目标位置")
        
        assert task.name == "navigate_room"
        assert len(task.subtasks) > 0
    
    def test_decompose_custom_task(self):
        """测试自定义任务分解"""
        planner = TaskPlanner()
        task = planner.decompose("执行一些未知操作")
        
        assert task.name == "custom_task"
        assert len(task.subtasks) == 4  # analyze, plan, execute, verify
    
    def test_execute_task(self):
        """测试任务执行"""
        planner = TaskPlanner()
        task = planner.decompose("拾取物体")
        
        result = planner.execute(task)
        assert result is True
        assert task.status == "completed"
    
    def test_task_history(self):
        """测试任务历史"""
        planner = TaskPlanner()
        planner.decompose("任务1")
        planner.decompose("任务2")
        
        history = planner.get_task_history()
        assert len(history) == 2
        assert history[0]["name"] is not None
    
    def test_task_add_subtask(self):
        """测试添加子任务"""
        task = Task(name="parent")
        subtask = Task(name="child")
        task.add_subtask(subtask)
        
        assert len(task.subtasks) == 1
        assert task.subtasks[0].name == "child"
