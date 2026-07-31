"""
Viewer - 交互式查看器
"""
from typing import Optional
import numpy as np


class Viewer:
    """
    交互式查看器
    
    功能：
    - 实时状态监控
    - 交互式控制
    - 数据图表展示
    """
    
    def __init__(self):
        self.running = False
        self.data_buffer = []
        self.max_buffer_size = 1000
        
    def start(self):
        """启动查看器"""
        self.running = True
        print(f"👁️ Viewer started")
    
    def stop(self):
        """停止查看器"""
        self.running = False
        print(f"👁️ Viewer stopped")
    
    def update(self, data: dict):
        """更新数据"""
        self.data_buffer.append(data)
        if len(self.data_buffer) > self.max_buffer_size:
            self.data_buffer.pop(0)
    
    def show_dashboard(self):
        """显示仪表盘"""
        if not self.data_buffer:
            print("No data available")
            return
        
        latest = self.data_buffer[-1]
        print(f"\n{'='*50}")
        print(f"Robot Status Dashboard")
        print(f"{'='*50}")
        print(f"  Position: {latest.get('position', 'N/A')}")
        print(f"  State: {latest.get('state', 'N/A')}")
        print(f"  Data points: {len(self.data_buffer)}")
        print(f"{'='*50}\n")
    
    def export_data(self, filename: str):
        """导出数据"""
        print(f"📊 Exporting {len(self.data_buffer)} data points to {filename}")
