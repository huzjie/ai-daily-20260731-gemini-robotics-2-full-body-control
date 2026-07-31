#!/usr/bin/env python3
"""
Gemini Robotics 2 Toolkit - Demo Script
演示全身机器人控制 AI 工具包的核心功能
"""

from robotics_toolkit import Robot, MotionController, MultiRobotCoordinator, TaskPlanner
from robotics_toolkit.simulation.env import SimulationEnvironment
import numpy as np


def demo_single_robot():
    """演示单机器人全身控制"""
    print("\n" + "="*60)
    print("📍 Demo 1: Single Robot Full-Body Control")
    print("="*60)
    
    # 创建机器人
    robot = Robot(name="Apollo", model="gemini_robotics_2")
    robot.connect()
    
    # 全身控制 - 移动到目标位置
    robot.control_full_body(
        target_position=(5, 3, 0),
        avoid_obstacles=True,
        speed=0.5
    )
    
    # 抓取物体
    robot.grasp("box_01")
    
    # 移动到另一个位置
    robot.control_full_body(
        target_position=(10, 8, 0),
        avoid_obstacles=True,
        speed=0.3
    )
    
    # 释放物体
    robot.release()
    
    # 获取状态
    state = robot.get_state()
    print(f"\n📊 Final State: {state['state']}, Position: {state['position']}")
    
    robot.disconnect()


def demo_multi_robot():
    """演示多机器人协同"""
    print("\n" + "="*60)
    print("📍 Demo 2: Multi-Robot Coordination")
    print("="*60)
    
    coordinator = MultiRobotCoordinator()
    
    # 添加多个机器人
    coordinator.add_robot("robot_1")
    coordinator.add_robot("robot_2")
    coordinator.add_robot("robot_3")
    
    # 协同执行拾取放置任务
    coordinator.coordinate_task("pick_and_place")
    
    # 获取系统状态
    status = coordinator.get_status()
    print(f"\n📊 System Status: {status['num_robots']} robots active")


def demo_task_planning():
    """演示智能任务规划"""
    print("\n" + "="*60)
    print("📍 Demo 3: Intelligent Task Planning")
    print("="*60)
    
    planner = TaskPlanner()
    
    # 分解复杂任务
    task = planner.decompose("穿越房间并拾取物体放到桌子上")
    
    # 执行任务
    planner.execute(task)
    
    # 查看任务历史
    history = planner.get_task_history()
    print(f"\n📊 Task History: {len(history)} tasks executed")


def demo_simulation():
    """演示仿真环境"""
    print("\n" + "="*60)
    print("📍 Demo 4: Simulation Environment")
    print("="*60)
    
    env = SimulationEnvironment()
    env.load_robot("sim_robot")
    
    # 渲染场景
    env.render()
    
    # 启动仿真
    env.start()
    
    # 获取观测数据
    observations = env.get_observations()
    print(f"\n📊 Collected {len(observations)} observations")


def demo_motion_planning():
    """演示运动规划"""
    print("\n" + "="*60)
    print("📍 Demo 5: Motion Planning")
    print("="*60)
    
    robot = Robot(name="Planner", model="gemini_robotics_2")
    robot.connect()
    
    controller = MotionController(robot=robot)
    
    # 规划轨迹
    start = np.array([0.0, 0.0, 0.0])
    end = np.array([5.0, 5.0, 0.0])
    
    trajectory = controller.plan_trajectory(start, end, duration=2.0)
    print(f"\n📊 Planned trajectory with {len(trajectory)} points")
    
    # 执行轨迹
    controller.execute_trajectory(trajectory)
    
    robot.disconnect()


if __name__ == "__main__":
    print("🤖 Gemini Robotics 2 Toolkit - Demo")
    print("="*60)
    
    demo_single_robot()
    demo_multi_robot()
    demo_task_planning()
    demo_simulation()
    demo_motion_planning()
    
    print("\n" + "="*60)
    print("✅ All demos completed successfully!")
    print("="*60)
