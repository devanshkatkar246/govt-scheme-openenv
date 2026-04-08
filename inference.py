import os
import json
from env import SchemeEnv
from models import Action
from openai import OpenAI

API_BASE_URL = os.getenv("API_BASE_URL")
API_KEY = os.getenv("OPENAI_API_KEY", os.getenv("HF_TOKEN"))
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
HF_TOKEN = os.getenv("HF_TOKEN")

client = OpenAI(base_url=API_BASE_URL, api_key=API_KEY)

env = SchemeEnv()

obs = env.reset()

task = obs.task if hasattr(obs, "task") else obs.get("task", "unknown")
print(f"[START] task={task} env=SchemeEnv model={MODEL_NAME}")

done = False
step_count = 0
rewards = []

while not done:
    stage = getattr(obs, "_stage", 0) if hasattr(obs, "_stage") else obs.get("_stage", 0)
    
    prompt = f"""
    Citizen profile:
    {obs.model_dump_json() if hasattr(obs, 'model_dump_json') else str(obs)}

    You are in Stage {stage} of the environment progression.
    Return JSON:
    {{
        "schemes": [],
        "best": "",
        "reasoning": ""
    }}
    """

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )

        text = response.choices[0].message.content
        data = json.loads(text)
        
        action = Action(
            schemes=data.get("schemes", []),
            best=data.get("best", ""),
            reasoning=data.get("reasoning", text)
        )
    except Exception as e:
        action = Action(schemes=[], best="", reasoning="fallback")
        
    action_str = action.model_dump_json() if hasattr(action, 'model_dump_json') else str(action)
    action_str = action_str.replace('"', '\\"') # ensure it avoids breaking standard format parsers though exact schema dictates

    obs, reward, done, info = env.step(action)
    
    rewards.append(reward)
    step_count += 1

    print(f"[STEP] step={step_count} action={action_str} reward={reward:.2f} done={str(done).lower()} error=null")

score = sum(rewards) / len(rewards) if rewards else 0.0
score = min(max(score, 0.0), 1.0)
success = score > 0.5
steps = step_count
rewards_str = ",".join(f"{r:.2f}" for r in rewards)
print(f"[END] success={str(success).lower()} steps={steps} score={score:.2f} rewards={rewards_str}")
