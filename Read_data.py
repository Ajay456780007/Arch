import os
import numpy as np
import pandas as pd

from Sub_Functions.TaskScheduling import Task


def load_tasks_from_db(DB):
    if DB == "DB1":
        fold_path = "Dataset/Dataset1/GoCJ Google Cloud Jobs Dataset/GoCJ Google Cloud Jobs Dataset"
        listed_txt = os.listdir(fold_path)
        all_tasks = []
        for index, txt in enumerate(listed_txt):
            splitted = txt.split(".")
            if len(splitted) > 0 and splitted[0][-1] == "0":
                new_file_path = os.path.join(fold_path, txt)

                with open(new_file_path, "r") as f:
                    for idx, line in enumerate(f):
                        line = line.strip()

                        if not line:
                            continue

                        length = int(float(line))
                        # task = Task(task_id=idx, length=length)
                        task_data = {
                            "task_id": f"{index}_{idx}",
                            "JOB_Length": line,
                            "Arrival_time_s": np.random.randint(200, 950),
                            "Deadline_s": np.random.randint(10, 180),
                            "Required_Computational_MIPS": np.random.randint(500, 5000),
                            "latency_ms": np.random.randint(500, 5000),
                            "Energy_consumption_J": np.random.randint(200, 5000)
                        }
                        all_tasks.append(task_data)
        return all_tasks

    if DB == "DB2":
        tasks_list = []
        file_path1 = "Dataset/Dataset2/large_synthetic_tasks.csv"
        opened_csv = pd.read_csv(file_path1)

        for i in range(opened_csv.shape[0]):
            new_data = opened_csv.iloc[i]
            task_data = {
                "task_id": i,
                "JOB_Length": new_data["Task_Length_MIns"],
                "Arrival_time_s": new_data["Arrival_Time_s"],
                "Deadline_s": new_data["Deadline_s"],
                "Required_Computational_MIPS": new_data["Required_Computation_MIPS"],
                "latency_ms": new_data["Execution_Delay_ms"],
                "Energy_consumption_J": new_data["Energy_Consumption_J"]
            }
            tasks_list.append(task_data)
        return tasks_list


if __name__ == "__main__":

    tasks = load_tasks_from_db("DB2")

    print(f"Total tasks loaded: {len(tasks)}\n")

    for t in tasks:
        print(t)
