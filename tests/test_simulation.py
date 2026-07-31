"""
Test Simulation Environment
"""
import pytest
import numpy as np
from robotics_toolkit.simulation.env import SimulationEnvironment, SimulationConfig
from robotics_toolkit.simulation.physics import PhysicsEngine, RigidBody


class TestSimulationEnvironment:
    """仿真环境测试"""
    
    def test_initialization(self):
        """测试初始化"""
        env = SimulationEnvironment()
        assert env.running is False
        assert env.simulation_time == 0.0
    
    def test_load_robot(self):
        """测试加载机器人"""
        env = SimulationEnvironment()
        env.load_robot("test_robot")
        assert "test_robot" in env.robots
    
    def test_start_and_stop(self):
        """测试启动和停止"""
        config = SimulationConfig(max_simulation_time=0.01)
        env = SimulationEnvironment(config=config)
        env.load_robot("test_robot")
        env.start()
        
        assert env.simulation_time > 0
        assert not env.running
    
    def test_reset(self):
        """测试重置"""
        env = SimulationEnvironment()
        env.load_robot("test_robot")
        env.reset()
        
        assert env.simulation_time == 0.0
        assert len(env.observations) == 0
    
    def test_get_observations(self):
        """测试获取观测数据"""
        config = SimulationConfig(max_simulation_time=0.01)
        env = SimulationEnvironment(config=config)
        env.load_robot("test_robot")
        env.start()
        
        observations = env.get_observations()
        assert isinstance(observations, list)


class TestPhysicsEngine:
    """物理引擎测试"""
    
    def test_initialization(self):
        """测试初始化"""
        engine = PhysicsEngine()
        assert engine.gravity == 9.81
    
    def test_add_body(self):
        """测试添加刚体"""
        engine = PhysicsEngine()
        body = RigidBody(
            id="ball",
            mass=1.0,
            position=np.array([0.0, 0.0, 5.0])
        )
        engine.add_body(body)
        assert "ball" in engine.bodies
    
    def test_gravity_simulation(self):
        """测试重力模拟"""
        engine = PhysicsEngine(gravity=9.81)
        body = RigidBody(
            id="ball",
            mass=1.0,
            position=np.array([0.0, 0.0, 5.0])
        )
        engine.add_body(body)
        
        # 模拟多步
        for _ in range(100):
            engine.step()
        
        # 物体应该下落
        assert engine.bodies["ball"].position[2] < 5.0
    
    def test_ground_collision(self):
        """测试地面碰撞"""
        engine = PhysicsEngine()
        body = RigidBody(
            id="ball",
            mass=1.0,
            position=np.array([0.0, 0.0, 0.1])
        )
        engine.add_body(body)
        
        # 模拟足够步数让物体落地
        for _ in range(1000):
            engine.step()
        
        # 物体不应该穿透地面
        assert engine.bodies["ball"].position[2] >= 0.0
    
    def test_collision_detection(self):
        """测试碰撞检测"""
        engine = PhysicsEngine()
        body1 = RigidBody(id="b1", mass=1.0, position=np.array([0.0, 0.0, 0.0]))
        body2 = RigidBody(id="b2", mass=1.0, position=np.array([0.1, 0.0, 0.0]))
        
        engine.add_body(body1)
        engine.add_body(body2)
        
        collisions = engine.check_collisions()
        assert len(collisions) > 0
    
    def test_get_state(self):
        """测试获取状态"""
        engine = PhysicsEngine()
        state = engine.get_state()
        assert "bodies" in state
        assert "gravity" in state
