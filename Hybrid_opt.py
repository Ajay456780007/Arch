from Sub_Functions.IGWO import IGWO
from Sub_Functions.pgo import PDO


class HybridIGWO_PDO:
    def __init__(self, pop_size, max_iter,
                 num_tasks, num_vms):
        self.igwo = IGWO(pop_size, max_iter, num_tasks, num_vms)
        self.pdo = PDO(pop_size, num_tasks, num_vms)

    def optimize(self, fitness_func):
        # Exploration using PDO
        exploratory_solutions = self.pdo.explore()

        # Use best PDO solution as IGWO seed
        best_sol = exploratory_solutions[0]

        def seeded_fitness(sol):
            return fitness_func(sol)

        return self.igwo.optimize(seeded_fitness)
