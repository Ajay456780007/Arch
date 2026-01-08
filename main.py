# Your FogNode, FogSystem, Task, load_tasks_from_db EXACTLY as provided
# [Include all your class defs here]

from collections import deque
import numpy as np
import random

from Sub_Functions.Energy_priority_aware_scheduling import EnergyPerformanceScheduler, TaskQueue
from Sub_Functions.Fog_nodes import FogSystem
from Sub_Functions.Read_data import load_tasks_from_db
from Sub_Functions.vm_manager import VMManager
from Optimization.test_IGWO import IGWOLoadBalancer

class FrameworkOrchestrator:
    """
    Connects ALL your blocks: Fog Deployment → Tasks → Queue → Scheduling
    """

    def __init__(self, num_nodes=100, dataset="DB2"):
        self.fog_system = FogSystem(num_nodes)
        self.fog_nodes = self.fog_system.get_nodes()
        self.dataset = dataset
        self.task_queue = TaskQueue()
        self.scheduler = None
        self.vm_manager = VMManager(self.fog_nodes)
        self.vm_manager.deploy_initial_vms(vms_per_node=2)

    def load_and_queue_tasks(self):

        tasks_data = load_tasks_from_db(self.dataset)
        self.task_queue.add_tasks(tasks_data)
        print(f"✅ Loaded & queued {len(self.task_queue.queue)} tasks from {self.dataset}")

    def initialize_scheduler(self, alpha=0.6, beta=0.25, gamma=0.15):
        """Block 3: Init fog-aware scheduler"""
        self.scheduler = EnergyPerformanceScheduler(
            self.fog_nodes, alpha, beta, gamma
        )

    def run_task_scheduling(self):
        """Block 3: Energy-perf aware queue ordering"""
        if not self.scheduler:
            self.initialize_scheduler()

        scheduled_tasks = self.scheduler.schedule(list(self.task_queue.queue))
        print(f"✅ Scheduled {len(scheduled_tasks)} tasks (fog-aware)")

        # Stats
        feasible_count = sum(1 for t in scheduled_tasks if t.score != float('inf'))
        print(f"Feasible tasks: {feasible_count}/{len(scheduled_tasks)}")

        vms = framework.vm_manager.vms

        print(f"✅ Total VMs available: {len(vms)}")

        optimizer = IGWOLoadBalancer(scheduled_tasks, vms)
        assignment, cost = optimizer.optimize()

        return scheduled_tasks

    def print_top_tasks(self, top_n=5):
        """Debug: Show top scheduled"""
        scheduled = self.scheduler.schedule(list(self.task_queue.queue))
        print("\n🏆 Top scheduled tasks (lowest score = highest priority):")
        for t in scheduled[:top_n]:
            feasible_nodes = [n.node_id for n in self.fog_nodes if self.scheduler.is_feasible(t, n)]
            print(f"  {t} | score={t.score:.1f} | feasible_nodes={len(feasible_nodes)}: {feasible_nodes[:3]}...")

    def summary(self):
        """Full system status"""
        print("\n=== FRAMEWORK STATUS ===")
        print(f"Fog nodes deployed: {len(self.fog_nodes)}")
        print(f"Task queue size: {len(self.task_queue.queue)}")
        self.print_top_tasks(3)


# 🚀 MAIN EXECUTION
if __name__ == "__main__":
    # Create framework
    framework = FrameworkOrchestrator(num_nodes=20, dataset="DB2")

    # Run pipeline
    framework.load_and_queue_tasks()
    framework.run_task_scheduling()
    framework.summary()

