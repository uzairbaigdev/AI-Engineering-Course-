"""Simulate an agent reward system over several episodes."""

agent_name = "Nova"

action_rewards = {
    "complete_task": 10,
    "help_user": 8,
    "explore": 2,
    "wait": 0,
    "make_error": -5,
}


def process_action(action, total_reward):
    """Apply the reward or penalty for an action and return the updated total."""
    if action in action_rewards:
        reward = action_rewards[action]
    else:
        reward = -2
        print("Unknown action; applying a -2 penalty.")

    total_reward += reward
    return reward, total_reward


def run_simulation(name, selected_actions):
    """Run each selected action as one episode and print a final summary."""
    total_reward = 0

    print(f"Agent Reward Management: {name}")
    for episode, action in enumerate(selected_actions, start=1):
        reward, total_reward = process_action(action, total_reward)
        print(
            f"Episode {episode}: action={action}, reward={reward:+}, "
            f"total reward={total_reward}"
        )

    print("\nFinal reward summary")
    print(f"Agent: {name}")
    print(f"Episodes completed: {len(selected_actions)}")
    print(f"Final total reward: {total_reward}")


# The action sequence is fixed to keep this a simple reward simulation.
episodes = ["complete_task", "help_user", "explore", "make_error", "complete_task"]
run_simulation(agent_name, episodes)
