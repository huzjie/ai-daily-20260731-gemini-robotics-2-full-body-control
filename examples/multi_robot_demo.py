#!/usr/bin/env python3
"""
Multi-Robot Coordination Demo
演示多机器人协同场景
"""

from robotics_toolkit import MultiRobotCoordinator, TaskPlanner
from robotics_toolkit.simulation.env import SimulationEnvironment


def main():
    print("🤖 Multi-Robot Coordination Demo")
    print("="*60)
    
    # 创建仿真环境
    env = SimulationEnvironment()
    
    # 创建协调器
    coordinator = MultiRobotCoordinator()
    
    # 添加 3 个机器人
    print("\n📝 Setting up robots...")
    coordinator.add_robot("robot_alpha")
    coordinator.add_robot("robot_beta")
    coordinator.add_robot("robot_gamma")
    
    # 执行巡逻任务
    print("\n🎯 Starting patrol mission...")
    coordinator.coordinate_task("patrol")
    
    # 检查冲突
    conflicts = coordinator.check_conflicts()
    if conflicts:
        print(f"\n⚠️ Found {len(conflicts)} conflicts:")
        for conflict in conflicts:
            print(f"  - {conflict}")
    else:
        print("\n✅ No conflicts detected")
    
    # 负载均衡
    print("\n⚖️ Balancing workload...")
    coordinator.balance_load()
    
    # 获取最终状态
    status = coordinator.get_status()
    print(f"\n📊 Final Status:")
    print(f"  Active robots: {status['num_robots']}")
    print(f"  Pending tasks: {status['pending_tasks']}")
    
    print("\n✅ Demo completed!")


if __name__ == "__main__":
    main()
