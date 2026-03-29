from fastapi import FastAPI
from src.models import Observation, Action, Reward
from src.grader import calculate_score
from src.env_logic import SupportEnv

app = FastAPI()
env = SupportEnv()

@app.post("/reset")
def reset() -> Observation:
    return env.reset()

@app.post("/step")
def step(action: Action) -> Reward:
    # 1. Score calculate karein
    ground_truth = env.get_ground_truth()
    score = calculate_score(env.tasks[env.current_task_index]["id"], action.dict(), ground_truth)
    
    # 2. Check karein kya aur tasks hain
    is_done = env.next_task()
    
    return Reward(
        score=score,
        done=is_done,
        info={"message": "Step processed successfully"}
    )

@app.get("/state")
def state():
    return {
        "current_index": env.current_task_index,
        "total_tasks": len(env.tasks),
        "status": "active"
    }