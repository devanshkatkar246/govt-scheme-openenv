from env import SchemeEnv

env = SchemeEnv()

def reset():
    """HuggingFace Space inference /reset endpoint compliance ping."""
    return env.reset()

if __name__ == "__main__":
    print("OpenEnv Container Loaded Successfully!")
