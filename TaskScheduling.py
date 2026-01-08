import random
import numpy as np


class Task:
    def __init__(self, task_id, length, Arrival_time_s, Deadline_s, Required_Computational_MIPS, latency_ms,
                 Energy_consumption_J):
        self.task_id = task_id
        self.length = length  # Million Instructions (MI)
        self.Arrival_time = Arrival_time_s
        self.deadline = Deadline_s
        self.Computational_MIPS = Required_Computational_MIPS
        self.latency = latency_ms
        self.Energy_consumption_J = Energy_consumption_J
        self.ram_required = np.random.choice([2, 4, 8, 16])
        self.bandwidth_req = np.random.choice([10, 50, 100, 1000])
        # Derived / synthetic attributes
        self.cpu_required = random.choice([1, 2, 4])
        self.memory_required = random.choice([256, 512, 1024])  # MB
        # self.deadline = random.uniform(1.0, 10.0)  # seconds
        self.priority = random.choice([1, 2, 3])  # 1=high, 3=low

        # Runtime attributes
        self.assigned_vm = None
        self.start_time = None
        self.finish_time = None

    def __repr__(self):
        return (
            f"Task(id={self.task_id}, length={self.length}, "
            f"cpu={self.cpu_required}, mem={self.memory_required}, "
            f"deadline={self.deadline:.2f}, priority={self.priority})"
            f"Arrival_Time:{self.Arrival_time}, Computational_MIPS:{self.Computational_MIPS}"
            f"latency_ms:{self.latency}, Energy_consumption:{self.Energy_consumption_J}"
            f"ram_required:{self.ram_required} , Bandwidth_required:{self.bandwidth_req}"
        )
