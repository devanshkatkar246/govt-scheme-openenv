from env import SchemeEnv

from models import Action

env = SchemeEnv()

obs = env.reset()
print("Citizen:", obs.model_dump())

action = Action(
    schemes=["PMAY-U"],
    best="PMAY-U",
    reasoning="low income housing support"
)

# Emulate 3 steps pushing through the pipeline with identical structure (to see bounds)
for i in range(3):
    obs, reward, done, info = env.step(action)
    print(f"\nStep {i} Reward:", reward)
    print(f"Step {i} Info:", info)
