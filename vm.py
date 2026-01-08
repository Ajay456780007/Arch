class VM:
    def __init__(
        self,
        vm_id,
        host_node,
        cpu,
        ram_gb,
        storage_gb,
        bandwidth_mbps,
        mips,
        energy_rate
    ):
        """
        host_node : FogNode object
        cpu       : CPU cores allocated
        ram_gb    : RAM allocated
        storage_gb: Storage allocated
        bandwidth : Network bandwidth
        mips      : Processing speed
        energy_rate : Joules per second
        """
        self.vm_id = vm_id
        self.host_node = host_node

        # Resource allocation
        self.cpu = cpu
        self.ram_gb = ram_gb
        self.storage_gb = storage_gb
        self.bandwidth_mbps = bandwidth_mbps
        self.mips = mips
        self.energy_rate = energy_rate

        # Runtime status
        self.status = "IDLE"      # IDLE | ACTIVE | BUSY
        self.current_task = None
        self.busy_until = 0.0
        self.used_energy = 0.0
        self.total_exec_time = 0.0

    def assign_task(self, task, current_time):
        """Assign a task to this VM"""
        exec_time = task.length / self.mips

        self.current_task = task
        self.status = "ACTIVE"
        self.busy_until = current_time + exec_time

        self.used_energy += exec_time * self.energy_rate
        self.total_exec_time += exec_time

        task.assigned_vm = self.vm_id
        task.start_time = current_time
        task.finish_time = self.busy_until

        return exec_time

    def release_if_done(self, current_time):
        """Release VM if task completed"""
        if self.status == "ACTIVE" and current_time >= self.busy_until:
            self.current_task = None
            self.status = "IDLE"

    def __repr__(self):
        return (
            f"VM(id={self.vm_id}, status={self.status}, "
            f"host=Fog{self.host_node.node_id}, "
            f"CPU={self.cpu}, RAM={self.ram_gb}GB, "
            f"MIPS={self.mips:.1f})"
        )
