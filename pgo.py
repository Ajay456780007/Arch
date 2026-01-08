import random
import copy

class PDO:
    def __init__(self, pop_size, num_tasks, num_vms):
        self.pop_size = pop_size
        self.num_tasks = num_tasks
        self.num_vms = num_vms

    def explore(self):
        return [
            [random.randint(0, self.num_vms - 1)
             for _ in range(self.num_tasks)]
            for _ in range(self.pop_size)
        ]
