import random
from Sub_Functions.vm import VM

class VMManager:
    def __init__(self, fog_nodes):
        """
        fog_nodes : list of FogNode objects
        """
        self.fog_nodes = fog_nodes
        self.vms = []
        self.vm_counter = 0

    # --------------------------------------------------
    # VM CREATION
    # --------------------------------------------------
    def create_vm_on_node(self, node):
        """Create one VM on a fog node"""
        cpu = random.choice([1, 2])
        ram_gb = random.choice([2, 4, 8])
        storage_gb = random.choice([10, 20, 50])
        bandwidth_mbps = random.choice([10, 50, 100])
        mips = random.uniform(500, node.processing_speed)
        energy_rate = random.uniform(1.0, 5.0)

        vm = VM(
            vm_id=self.vm_counter,
            host_node=node,
            cpu=cpu,
            ram_gb=ram_gb,
            storage_gb=storage_gb,
            bandwidth_mbps=bandwidth_mbps,
            mips=mips,
            energy_rate=energy_rate
        )

        self.vms.append(vm)
        self.vm_counter += 1

    def deploy_initial_vms(self, vms_per_node=2):
        """Create VMs for all fog nodes"""
        for node in self.fog_nodes:
            for _ in range(vms_per_node):
                self.create_vm_on_node(node)

    # --------------------------------------------------
    # VM STATUS HANDLING
    # --------------------------------------------------
    def get_idle_vms(self):
        return [vm for vm in self.vms if vm.status == "IDLE"]

    def get_active_vms(self):
        return [vm for vm in self.vms if vm.status == "ACTIVE"]

    def update_vm_states(self, current_time):
        for vm in self.vms:
            vm.release_if_done(current_time)

    # --------------------------------------------------
    # DEBUG / INFO
    # --------------------------------------------------
    def summary(self):
        print("\n--- VM MANAGER STATUS ---")
        for vm in self.vms:
            print(vm)
