import numpy as np
from Optimization.Fitness import load_balancing_fitness
from Optimization.OptimizationUtils import position_to_vm_mapping
from Sub_Functions.IGWO import IGWO   # your code

class IGWOLoadBalancer:
    def __init__(self, tasks, vms, pop_size=20, max_iter=50):
        self.tasks = tasks
        self.vms = vms

        self.n_tasks = len(tasks)
        self.n_vms = len(vms)

        self.lower_bound = [0] * self.n_tasks
        self.upper_bound = [self.n_vms - 1] * self.n_tasks

        self.igwo = IGWO(
            lower_bound=self.lower_bound,
            upper_bound=self.upper_bound,
            max_iter=max_iter,
            pop_size=pop_size,
            n_var=self.n_tasks,
            log=True
        )

        self.igwo.set_objective_function(
            lambda pos: load_balancing_fitness(pos, self.tasks, self.vms)
        )

    def optimize(self):
        self.igwo.run()
        best_position = self.igwo.get_global_best_position()
        best_cost = self.igwo.get_global_best_cost()

        assignment = position_to_vm_mapping(best_position, self.n_vms)
        return assignment, best_cost
