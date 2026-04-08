import os
import json
import argparse
from typing import Dict, Any
from env import SchemeEnv
from models import Observation, Action

class RuleBasedBaselineAgent:
    """Robust rule-based logic natively navigating across explicit trajectory limits"""
    def act(self, state: Observation) -> Action:
        occupation = getattr(state, "occupation", "").lower()
        age = getattr(state, "age", 0)
        category = getattr(state, "category", "")
        stage = getattr(state, "stage", 0)
        
        schemes = []
        best = ""
        reason = ""
        
        if "farmer" in occupation:
            schemes = ["PM Kisan", "Crop Insurance"]
            best = "PM Kisan"
            reason = "Farmer from low income group needing direct income support."
        elif "student" in occupation:
            schemes = ["Post Matric Scholarship OBC", "Sukanya Samriddhi Yojana"]
            best = "Post Matric Scholarship OBC" if category == "OBC" else "Sukanya Samriddhi Yojana"
            reason = "Student pursuing higher education."
        elif "startup" in occupation:
            schemes = ["Startup India Seed Fund"]
            best = "Startup India Seed Fund"
            reason = "Women entrepreneur targeting seed funding."
        elif age >= 60:
            schemes = ["IGNOAPS", "MGNREGA"]
            best = "IGNOAPS"
            reason = "Elderly citizen requires passive pension support."
        elif "unemployed" in occupation:
            schemes = ["PM Kaushal Vikas Yojana", "NDIS"]
            best = "PM Kaushal Vikas Yojana"
            reason = "Unemployed youth needs skills."
        else:
            schemes = ["MGNREGA", "PMAY-G", "PM Van Dhan Yojana"]
            best = "PMAY-G"
            reason = "Rural laborer primarily benefits from housing scheme."
            
        if stage == 0:
            return Action(schemes=schemes)
        elif stage == 1:
            return Action(best=best)
        elif stage == 2:
            return Action(reasoning=reason)
        else:
            return Action()

class OpenAIBaselineAgent:
    """True OpenEnv Model Inference Execution referencing default OPENAI_API_KEY variables"""
    def __init__(self):
        try:
            from openai import OpenAI
            self.client = OpenAI() # Inherits OPENAI_API_KEY directly from environment properties
        except ImportError:
            raise ImportError("Please install openai: pip install openai")

    def act(self, state: Observation) -> Action:
        stage = getattr(state, "stage", 0)
        if stage == 0:
            format_str = '{"schemes": ["Scheme A", "Scheme B"]}'
        elif stage == 1:
            format_str = '{"best": "Best scheme name"}'
        else:
            format_str = '{"reasoning": "Rationale description"}'

        prompt = f"""
        Citizen profile:
        {state.model_dump_json()}
        
        Stage {stage} trajectory required.
        Return explicitly valid JSON matching:
        {format_str}
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                response_format={"type": "json_object"},
                messages=[{"role":"user","content":prompt}]
            )
            raw_json = response.choices[0].message.content
            action_data = json.loads(raw_json)
            return Action(**action_data)
        except Exception as e:
            print(f"OpenAI Integration Error during Stage {stage}: {e}")
            return Action()

def demo_agent(agent_type="rule", num_episodes=1):
    print(f"Demostrating {agent_type} agent over {num_episodes} episode...")
    env = SchemeEnv()
    
    if agent_type == "openai" and os.environ.get("OPENAI_API_KEY"):
        agent = OpenAIBaselineAgent()
    else:
        if agent_type == "openai":
            print("Warning: Missing OPENAI_API_KEY. Falling back to baseline rule-based routing.")
        agent = RuleBasedBaselineAgent()
        
    for i in range(num_episodes):
        obs = env.reset()
        done = False
        print(f"\n--- Episode {i+1} ---")
        while not done:
            action = agent.act(obs)
            obs, reward, done, info = env.step(action)
            print(f"Stage: {info['stage']}, Action: {action.model_dump_json()}, Yield: {reward:.2f}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent", type=str, default="rule", choices=["rule", "openai"])
    args = parser.parse_args()
    demo_agent(args.agent, num_episodes=1)
