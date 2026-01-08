import random


class FogNode:
    def __init__(
            self,
            node_id,
            cpu_cores,
            ram_gb,
            storage_gb,
            energy_joule,
            bandwidth_mbps,
            processing_speed,
            active_duration,
            latency
    ):
        self.node_id = node_id

        # Resource capacities
        self.cpu_cores = cpu_cores
        self.ram_gb = ram_gb
        self.storage_gb = storage_gb
        self.energy_joule = energy_joule
        self.bandwidth_mbps = bandwidth_mbps
        self.latency = latency

        # Performance parameters
        self.processing_speed = processing_speed  # MIPS
        self.active_duration = active_duration  # seconds

        # Runtime parameters
        self.current_cpu_load = 0.0
        self.current_ram_load = 0.0
        self.current_energy_used = 0.0
        self.is_active = True

    def __repr__(self):
        return (
            f"FogNode(id={self.node_id}, CPU={self.cpu_cores}, "
            f"RAM={self.ram_gb}GB, Energy={self.energy_joule}J, "
            f"Speed={self.processing_speed} MIPS) , Latency={self.latency} ms"
        )


class FogSystem:
    def __init__(self, num_nodes, seed=42):
        """
        num_nodes : number of fog nodes to deploy
        seed      : for reproducibility
        """
        self.num_nodes = num_nodes
        self.fog_nodes = []

        random.seed(seed)

        self.deploy_nodes()

    def deploy_nodes(self):
        """
        Create heterogeneous fog nodes
        """
        for i in range(self.num_nodes):
            cpu_cores = random.choice([1, 2, 4, 6])
            ram_gb = random.choice([4, 8, 16, 32])
            storage_gb = random.choice([50, 100, 200])
            energy_joule = random.uniform(5000, 20000)
            bandwidth_mbps = random.choice([10, 50, 100, 1000])
            processing_speed = random.uniform(500, 3000)  # MIPS
            active_duration = random.uniform(1000, 10000)  # seconds
            latency = random.uniform(50.7874, 2500.54758)  # millisecond

            node = FogNode(
                node_id=i,
                cpu_cores=cpu_cores,
                ram_gb=ram_gb,
                storage_gb=storage_gb,
                energy_joule=energy_joule,
                bandwidth_mbps=bandwidth_mbps,
                processing_speed=processing_speed,
                active_duration=active_duration,
                latency=latency
            )

            self.fog_nodes.append(node)

    def get_nodes(self):
        return self.fog_nodes

    def summary(self):
        print("\n--- Fog Node Deployment Summary ---")
        for node in self.fog_nodes:
            print(node)


if __name__ == "__main__":
    fog_system = FogSystem(num_nodes=100)

    fog_system.summary()
