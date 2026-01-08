import numpy as np

def calculate_fitness(solution, tasks, vms,
                      w1=0.5, w2=0.3, w3=0.2):
    """
    solution: list mapping task -> vm
    """

    vm_load = {vm.vm_id: 0.0 for vm in vms}
    vm_energy = {vm.vm_id: 0.0 for vm in vms}

    for task, vm_id in zip(tasks, solution):
        vm = next(v for v in vms if v.vm_id == vm_id)
        exec_time = task.length / vm.mips

        vm_load[vm_id] += exec_time
        vm_energy[vm_id] += exec_time * vm.energy_rate

    makespan = max(vm_load.values())
    energy = sum(vm_energy.values())
    imbalance = np.std(list(vm_load.values()))

    fitness = w1 * makespan + w2 * energy + w3 * imbalance
    return fitness
