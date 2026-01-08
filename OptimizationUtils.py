import numpy as np

def position_to_vm_mapping(position, num_vms):
    """
    Convert continuous IGWO position → discrete VM assignment
    """
    mapping = []
    for x in position:
        vm_id = int(round(x))
        vm_id = max(0, min(num_vms - 1, vm_id))
        mapping.append(vm_id)
    return mapping
