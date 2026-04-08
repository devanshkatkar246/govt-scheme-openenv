import numpy as np
from env import SchemeEnv
from run_agent import RuleBasedBaselineAgent

def evaluate_agent(agent_fn, num_episodes=10, seed=42):
    """
    Deterministically evaluates an agent generating strict OpenEnv reproducible baseline fractions.
    """
    env = SchemeEnv()
    env.seed(seed)
    
    total_reward = 0.0
    for i in range(num_episodes):
        obs = env.reset()
        done = False
        episode_reward = 0.0
        
        while not done:
            action = agent_fn(obs)
            obs, reward, done, info = env.step(action)
            episode_reward += reward
            
        total_reward += episode_reward
        
    avg_reward = total_reward / num_episodes
    print(f"Baseline Score: {avg_reward:.2f}")
    return avg_reward

if __name__ == "__main__":
    agent = RuleBasedBaselineAgent()
    # Execute exactly 10 episodes as dictated for grader tests
    evaluate_agent(agent.act, num_episodes=10, seed=123)
