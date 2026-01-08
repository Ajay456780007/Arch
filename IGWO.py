import numpy as np
import random
import math

def clamp(x, min_val, max_val):
    """Clamp a value between min and max."""
    return max(min_val, min(max_val, x))

class Wolf:
    def __init__(self):
        self.position = None
        self.cost = 2e10

class LeaderWolf:
    def __init__(self):
        self.alpha = Wolf()
        self.beta = Wolf()
        self.delta = Wolf()

class IGWO:
    def __init__(self, lower_bound, upper_bound, max_iter, pop_size, n_var,
                 max_weight=2.2, min_weight=0.02, log=True):
        self.lower_bound = np.array(lower_bound, dtype=float)
        self.upper_bound = np.array(upper_bound, dtype=float)
        self.max_iter = max_iter
        self.pop_size = pop_size
        self.n_var = n_var
        self.max_weight = max_weight
        self.min_weight = min_weight
        self.log = log
        self.alpha_weight = 0.0
        self.beta_weight = 0.0
        self.delta_weight = 0.0
        self.alpha_growth_factor = 2.0
        self.delta_growth_factor = 3.0
        self.objective_func = None
        self.population = None
        self.global_best = LeaderWolf()
        self.global_best_position = None
        self.global_best_cost = 0.0

    def set_objective_function(self, func):
        """Set the objective function."""
        self.objective_func = func

    def generate_random(self, lower=0.0, upper=1.0):
        """Generate random float in [lower, upper]."""
        return random.uniform(lower, upper)

    def generate_random_int(self, n):
        """Generate random int in [0, n]."""
        return random.randint(0, n)

    def run(self):
        """Run the IGWO optimization."""
        if self.objective_func is None:
            print("Objective function is not defined. Please use set_objective_function().")
            return False

        if len(self.lower_bound) != self.n_var or len(self.upper_bound) != self.n_var:
            print("Size of lower/upper bound does not match n_var.")
            return False

        # Initialize population
        self.population = [Wolf() for _ in range(self.pop_size)]
        for i in range(self.pop_size):
            pos = np.array([self.generate_random(self.lower_bound[j], self.upper_bound[j])
                           for j in range(self.n_var)])
            self.population[i].position = pos
            self.population[i].cost = self.objective_func(pos)

        # Initialize leaders with first wolves
        self.global_best.alpha.cost = np.inf
        self.global_best.beta.cost = np.inf
        self.global_best.delta.cost = np.inf
        self.update_global_best_position()

        for iteration in range(1, self.max_iter + 1):
            self.update_global_best_position()
            self.calculate_weight(iteration)
            self.optimize()
            self.global_best_position = self.global_best.alpha.position.copy()
            self.global_best_cost = self.global_best.alpha.cost

            if self.log:
                print(f"[INFO] Iteration: {iteration} >>>\tBest Cost: {self.global_best_cost}")

        print("[INFO] Completed.")
        return True

    def get_global_best_position(self):
        """Get best position."""
        return self.global_best_position

    def get_global_best_cost(self):
        """Get best cost."""
        return self.global_best_cost

    def update_global_best_position(self):
        """Update alpha, beta, delta wolves."""
        for wolf in self.population:
            if wolf.cost < self.global_best.alpha.cost:
                self.global_best.alpha.position = wolf.position.copy()
                self.global_best.alpha.cost = wolf.cost
            elif (wolf.cost > self.global_best.alpha.cost and
                  wolf.cost < self.global_best.beta.cost):
                self.global_best.beta.position = wolf.position.copy()
                self.global_best.beta.cost = wolf.cost
            elif (wolf.cost > self.global_best.alpha.cost and
                  wolf.cost > self.global_best.beta.cost and
                  wolf.cost < self.global_best.delta.cost):
                self.global_best.delta.position = wolf.position.copy()
                self.global_best.delta.cost = wolf.cost

    def calculate_weight(self, iteration):
        """Calculate alpha, beta, delta weights per paper equations."""
        ratio = iteration / self.max_iter
        self.alpha_weight = (self.max_weight *
                            math.exp(math.pow(ratio, self.alpha_growth_factor) *
                                    math.log(self.min_weight / self.max_weight)))
        self.delta_weight = (self.max_weight *
                            math.exp(math.pow(ratio, self.delta_growth_factor) *
                                    math.log(self.min_weight / self.max_weight)))
        self.beta_weight = 0.5 * (self.alpha_weight + self.delta_weight)

    def optimize(self):
        """Core optimization: GWO + DLH position selection."""
        for curr_wolf in self.population:
            # GWO position
            radius = 0.0
            gwo_pos = np.zeros(self.n_var)
            for d in range(self.n_var):
                a1 = self.alpha_weight * (2 * self.generate_random() - 1)
                a2 = self.beta_weight * (2 * self.generate_random() - 1)
                a3 = self.delta_weight * (2 * self.generate_random() - 1)
                c1, c2, c3 = [2 * self.generate_random() for _ in range(3)]

                x1 = (self.global_best.alpha.position[d] -
                      a1 * abs(c1 * self.global_best.alpha.position[d] - curr_wolf.position[d]))
                x2 = (self.global_best.beta.position[d] -
                      a2 * abs(c2 * self.global_best.beta.position[d] - curr_wolf.position[d]))
                x3 = (self.global_best.delta.position[d] -
                      a3 * abs(c3 * self.global_best.delta.position[d] - curr_wolf.position[d]))

                x_new = (x1 + x2 + x3) / 3.0
                gwo_pos[d] = clamp(x_new, self.lower_bound[d], self.upper_bound[d])
                radius += (curr_wolf.position[d] - gwo_pos[d]) ** 2

            radius = math.sqrt(radius)

            # DLH position
            indices = self.get_neighborhood_index(curr_wolf, radius)
            dlh_pos = self.calculate_dl_position(curr_wolf, indices)

            # Select better position
            gwo_cost = self.objective_func(gwo_pos)
            dlh_cost = self.objective_func(dlh_pos)
            if gwo_cost < dlh_cost:
                curr_wolf.position = gwo_pos.copy()
                curr_wolf.cost = gwo_cost
            else:
                curr_wolf.position = dlh_pos.copy()
                curr_wolf.cost = dlh_cost

    def get_neighborhood_index(self, curr_wolf, radius):
        """Get indices of neighbors within radius."""
        indices = []
        for i, neigh in enumerate(self.population):
            dist = np.linalg.norm(curr_wolf.position - neigh.position)
            if dist <= radius:
                indices.append(i)
        return indices

    def calculate_dl_position(self, curr_wolf, indices):
        """Calculate DLH position using random neighbor and population member."""
        dlh_pos = np.zeros(self.n_var)
        for d in range(self.n_var):
            if len(indices) > 0:
                neigh_idx = self.generate_random_int(len(indices) - 1)
                pop_idx = self.generate_random_int(self.pop_size - 1)
                dlh = (curr_wolf.position[d] + self.generate_random() *
                       (self.population[indices[neigh_idx]].position[d] -
                        self.population[pop_idx].position[d]))
            else:
                dlh = curr_wolf.position[d]
            dlh_pos[d] = clamp(dlh, self.lower_bound[d], self.upper_bound[d])
        return dlh_pos
