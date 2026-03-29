import json
import os
from src.models import Observation, Reward

class SupportEnv:
    def __init__(self):
        self.tasks = []
        self.current_task_index = 0
        self.load_tasks()

    def load_tasks(self):
        """Data folder se tasks load karne ke liye"""
        # Hum easy, medium aur hard teeno files ko combine kar sakte hain
        data_path = "data/"
        for filename in ["easy_tasks.json", "medium_tasks.json", "hard_tasks.json"]:
            full_path = os.path.join(data_path, filename)
            if os.path.exists(full_path):
                with open(full_path, "r") as f:
                    self.tasks.extend(json.load(f))
        
        if not self.tasks:
            # Fallback agar files empty hon toh
            self.tasks = [{
                "id": "default_01",
                "description": "Please triage this system alert: High CPU usage.",
                "ground_truth": {"category": "Technical", "refund": 0.0}
            }]

    def get_observation(self) -> Observation:
        """Current task ko Observation model mein convert karein"""
        task = self.tasks[self.current_task_index]
        return Observation(
            task_id=task["id"],
            description=task["description"],
            metadata={"difficulty": "adaptive"}
        )

    def reset(self):
        """Environment ko shuruat se start karein"""
        self.current_task_index = 0
        return self.get_observation()

    def get_ground_truth(self):
        """Grader ke liye correct answers nikaalne ke liye"""
        return self.tasks[self.current_task_index]["ground_truth"]

    def next_task(self):
        """Agle task par jaane ke liye (Done logic)"""
        self.current_task_index += 1
        if self.current_task_index >= len(self.tasks):
            return True # Saare tasks khatam
        return False