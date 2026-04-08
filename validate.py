from env import SchemeEnv
from run_agent import RuleBasedBaselineAgent

def run_validation():
    print("Running Formal Trajectory Validation...")
    env = SchemeEnv(seed=42)
    agent = RuleBasedBaselineAgent()
    
    total_reward = 0.0
    episodes = 5
    
    for i in range(episodes):
        obs = env.reset()
        done = False
        episode_reward = 0.0
        
        while not done:
            action = agent.act(obs)
            obs, reward, done, info = env.step(action)
            episode_reward += reward
            assert reward >= 0.0, f"Negative Step Output: {reward}"
            
        print(f"Episode {i+1}: Task [{getattr(obs, 'task', 'None')}], Cumulative Reward: {episode_reward:.2f}, Final Stage: {info.get('stage')}")
        
        assert 0.0 <= episode_reward <= 1.0, f"Reward {episode_reward} out of bounds!"
        assert done is True, "Episode lock failed to trigger."
        assert "eligible_score" in info, "Missing logging schema."
        
        total_reward += episode_reward
        
    avg_reward = total_reward / episodes
    print("-" * 30)
    print(f"Validation Completed!")
    print(f"Final Average Reward: {avg_reward:.2f}")
    assert 0.0 <= avg_reward <= 1.0, "Score calculation failed bounds."

if __name__ == "__main__":
    run_validation()
