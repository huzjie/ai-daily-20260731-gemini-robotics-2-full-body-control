"""
Gemini Robotics 2 Toolkit
全身机器人控制 AI 开发工具包

基于谷歌 2026-07-31 发布的 Gemini Robotics 2 模型
支持从头到脚的全身人形机器人控制、多机器人协同、智能任务规划
"""

__version__ = "1.0.0"
__author__ = "AI Daily Agent"

from robotics_toolkit.core.robot import Robot
from robotics_toolkit.core.motion import MotionController
from robotics_toolkit.core.coordination import MultiRobotCoordinator
from robotics_toolkit.planning.task_planner import TaskPlanner
from robotics_toolkit.simulation.env import SimulationEnvironment

__all__ = [
    "Robot",
    "MotionController",
    "MultiRobotCoordinator",
    "TaskPlanner",
    "SimulationEnvironment",
]
