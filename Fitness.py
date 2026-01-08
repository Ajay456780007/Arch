import numpy as np
from Optimization.OptimizationUtils import position_to_vm_mapping

def load_balancing_fitness(position, tasks, vms,
                            w1=0.4, w2=0.3, w3=0.2, w4=0.1):
    """
    Minimize: makespan + energy + imbalance + latency
    """

    num_vms = len(vms)
    assignment = position_to_vm_mapping(position, num_vms)

    vm_time = np.zeros(num_vms)
    vm_energy = np.zeros(num_vms)
    vm_latency = np.zeros(num_vms)

    for task, vm_id in zip(tasks, assignment):
        vm = vms[vm_id]

        exec_time = task.length / vm.mips
        energy = exec_time * vm.energy_rate

        vm_time[vm_id] += exec_time
        vm_energy[vm_id] += energy
        vm_latency[vm_id] += vm.host_node.latency

    makespan = np.max(vm_time)
    total_energy = np.sum(vm_energy)
    imbalance = np.std(vm_time)
    avg_latency = np.mean(vm_latency)

    fitness = (
        w1 * makespan +
        w2 * total_energy +
        w3 * imbalance +
        w4 * avg_latency
    )

    return fitness
