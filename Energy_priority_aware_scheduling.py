import random
from collections import deque

from Sub_Functions.TaskScheduling import Task


# Assume Task class with: id, length (MI), cpu_req, ram_req, storage_req, bw_req, deadline, priority
# Your FogNode class (unchanged)

class EnergyPerformanceScheduler:
    def __init__(self, fog_nodes, alpha=0.5, beta=0.3, gamma=0.2):
        """
        Now requires fog_nodes for feasibility & metric computation.
        alpha: performance weight (exec time)
        beta: deadline urgency (1/deadline)
        gamma: priority weight
        """
        self.fog_nodes = fog_nodes
        self.alpha = alpha
        self.beta = beta
        self.gamma = gamma

    def is_feasible(self, task, node):
        """FIXED for YOUR Task attributes"""
        return (
                task.cpu_required <= node.cpu_cores and  # ← cpu_required (yours)
                task.ram_required <= node.ram_gb and  # ← ram_required (yours)
                (task.memory_required / 1024) <= node.storage_gb and  # memory_required MB → GB
                task.bandwidth_req <= node.bandwidth_mbps and  # ← bandwidth_req (yours)
                node.is_active and node.active_duration > 0
        )

    def compute_exec_metrics(self, task, node):
        """Est. exec time & energy on this node"""
        exec_time = task.length / node.processing_speed  # seconds
        energy = node.energy_joule * (exec_time / 3600)  # Scaled energy
        return exec_time, energy

    def compute_score(self, task):
        """Energy + Performance score: lower = higher priority"""
        feasible_nodes = [n for n in self.fog_nodes if self.is_feasible(task, n)]
        if not feasible_nodes:
            return float('inf')  # Infeasible: deprioritize

        # Best metrics across feasible nodes
        min_time, min_energy = min((self.compute_exec_metrics(task, n) for n in feasible_nodes))

        perf_score = min_time  # Performance: shorter time better
        urgency_score = 1 / task.deadline if task.deadline > 0 else 0
        prio_score = task.priority

        score = (self.alpha * perf_score +
                 self.beta * urgency_score +
                 self.gamma * prio_score)
        return score

    def schedule(self, tasks):
        """Sort tasks by score (fog-aware)"""
        for task in tasks:
            task.score = self.compute_score(task)
        scheduled_tasks = sorted(tasks, key=lambda t: t.score)
        return scheduled_tasks


class TaskQueue:
    def __init__(self):
        self.queue = deque()

    def add_tasks(self, tasks_data):  # tasks_data = list of dicts from load_tasks_from_db
        tasks = []
        for data in tasks_data:
            # EXACT mapping to your Task.__init__ params
            task = Task(
                task_id=data['task_id'],
                length=data['JOB_Length'],      # Note: your Task uses 'length', dict has 'JOB_Length'
                Arrival_time_s=data['Arrival_time_s'],
                Deadline_s=data['Deadline_s'],
                Required_Computational_MIPS=data['Required_Computational_MIPS'],
                latency_ms=data['latency_ms'],
                Energy_consumption_J=data['Energy_consumption_J']
            )
            tasks.append(task)
        self.queue.extend(tasks)
        print(f"✅ Created {len(tasks)} Task objects")
