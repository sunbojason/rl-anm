import gymnasium as gym
import gym_anm

def main():
    """
    A simple example of how to use the gym-anm environment.
    """
    env = gym.make("gym_anm:ANM6Easy-v0")
    obs, info = env.reset()

    for i in range(1000):
        action = env.action_space.sample()
        obs, reward, terminated, truncated, info = env.step(action)

        if terminated or truncated:
            print(f"Episode finished after {i+1} steps.")
            obs, info = env.reset()

    env.close()
    print("Finished example.")

if __name__ == "__main__":
    main()
