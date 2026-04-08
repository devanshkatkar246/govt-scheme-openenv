import json
from env import SchemeEnv
from models import Action

env = SchemeEnv()

obs = env.reset()
task = getattr(obs, "task", "unknown")

print(f"[START] task={task} env=SchemeEnv model=dummy")

done = False
step_count = 0
rewards = []

while not done:
    action = Action(
        schemes=["PM Kisan"],
        best="PM Kisan",
        reasoning="eligible farmer support scheme"
    )

    obs, reward, done, info = env.step(action)

    step_count += 1
    rewards.append(reward)

    print(
        f"[STEP] step={step_count} "
        f"action={json.dumps(action.model_dump())} "
        f"reward={reward:.2f} "
        f"done={str(done).lower()} "
        f"error=null"
    )

score = sum(rewards)/len(rewards) if rewards else 0.0

print(
    f"[END] success=true "
    f"steps={step_count} "
    f"score={score:.2f} "
    f"rewards={rewards}"
)