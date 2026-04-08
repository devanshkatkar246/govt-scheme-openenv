import random
import numpy as np
from typing import Dict, Any, Tuple, List
from data import PROFILES, SCHEMES_DB, get_profiles_by_task
from models import Observation, Action

class SchemeEnv:
    """
    OpenEnv Reinforcement Learning Multi-Step trajectory environment for Government Scheme Recommendation.
    Models decision-making used by digital governance assistants to improve scheme adoption.
    """
    def __init__(self, seed: int = 42):
        self.profiles = PROFILES
        self.current_profile: Dict[str, Any] = {}
        self.task_mode = "medium"
        self.stage = 0
        self.episode_reward = 0.0
        self.seed(seed)

    def seed(self, seed: int):
        """Sets the seed for reproducible deterministic states."""
        random.seed(seed)
        np.random.seed(seed)

    def reset(self, task: str = None, profile_id: str = None) -> Observation:
        """Resets the environment."""
        self.stage = 0
        self.episode_reward = 0.0
        
        if profile_id:
            candidates = [p for p in self.profiles if p['id'] == profile_id]
            self.current_profile = candidates[0] if candidates else random.choice(self.profiles)
        elif task:
            candidates = get_profiles_by_task(task)
            self.current_profile = random.choice(candidates) if candidates else random.choice(self.profiles)
        else:
            self.current_profile = random.choice(self.profiles)
            
        self.task_mode = self.current_profile['task']
        return self.state()

    def state(self) -> Observation:
        """Returns Observation class including dynamic noise."""
        if not self.current_profile:
            # Fallback initialization bounding
            return Observation(age=0, income=0, category="", occupation="", state="", task="", stage=0)
        
        state_dict = self.current_profile['profile'].copy()
        
        if self.task_mode == "hard":
            if "occupation" in state_dict:
                noise_postfix = random.choice([" + part time freelancer", " / informal gig worker", " + hobbyist"])
                state_dict["occupation"] = state_dict["occupation"] + noise_postfix
                
            irrelevant_noise = [
                {"has_pets": random.choice([True, False])},
                {"favorite_color": random.choice(["Blue", "Green", "Red"])},
                {"zodiac_sign": random.choice(["Libra", "Aries", "Taurus", "Gemini"])}
            ]
            state_dict.update(random.choice(irrelevant_noise))

        state_dict["task"] = self.task_mode
        state_dict["stage"] = self.stage
        return Observation(**state_dict)

    def step(self, action: Action) -> Tuple[Observation, float, bool, Dict]:
        """Trajectory Step. Receives structured Action Schema Pydantic."""
        if not self.current_profile:
            raise ValueError("Environment must be reset.")

        gt_schemes = set(self.current_profile['eligible_schemes'])
        gt_best = self.current_profile['best_scheme']
        gt_reason = self.current_profile['reasoning']
        
        step_reward = 0.0
        info = {
            "stage": self.stage,
            "task": self.task_mode,
            "eligible_score": 0.0,
            "best_score": 0.0,
            "reason_score": 0.0,
            "total_reward": 0.0
        }
        
        if self.stage == 0:
            pred_schemes = set(action.schemes) if action.schemes else set()
            correct_schemes = gt_schemes.intersection(pred_schemes)
            
            if len(gt_schemes) > 0:
                fraction = len(correct_schemes) / len(gt_schemes)
                step_reward += fraction * 0.3
            info["eligible_score"] = step_reward
            
        elif self.stage == 1:
            pred_best = action.best if action.best else ''
            if pred_best == gt_best:
                step_reward += 0.4
                
            if pred_best in gt_schemes:
                benefit_values = [SCHEMES_DB.get(s, {}).get("benefit_amount", 0) for s in gt_schemes]
                if benefit_values:
                    max_benefit = max(benefit_values)
                    pred_benefit = SCHEMES_DB.get(pred_best, {}).get("benefit_amount", 0)
                    if max_benefit > 0 and pred_benefit == max_benefit:
                        step_reward += 0.2
            info["best_score"] = step_reward
            
        elif self.stage == 2:
            pred_reason = action.reasoning if action.reasoning else ''
            if pred_reason and isinstance(pred_reason, str) and len(pred_reason.split()) >= 3:
                gt_words = set(gt_reason.lower().split())
                pred_words = set(pred_reason.lower().split())
                if len(gt_words.intersection(pred_words)) >= 2:
                    step_reward += 0.3
            info["reason_score"] = step_reward
        
        allowed_reward = 1.0 - self.episode_reward
        yield_reward = min(step_reward, allowed_reward)
        self.episode_reward += yield_reward
        self.stage += 1
        done = (self.stage >= 3)
        info["total_reward"] = self.episode_reward
        
        yield_reward = max(0.05, min(yield_reward, 0.95))
        
        return self.state(), yield_reward, done, info
