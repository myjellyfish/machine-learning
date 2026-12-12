from maze_env import Maze
from RL_brain import DeepQNetwork


def update():
    step = 0
    for episode in range(300):
        observation = env.reset()

        while True:
            env.render()

            action = RL.choose_action(str(observation))

            observation_, reward, done = env.step(action)
            RL.store_transition(str(observation), action, reward, str(observation_))
            step += 1
            if (step > 200) and (step % 5 == 0):
                RL.learn()
            observation = observation_
            if done:
                break
    print("game over")
    env.destroy()


if __name__ == "__main__":
    env = Maze()
    RL = DeepQNetwork(env.n_actions, env.n_features,
                    learning_rate=0.01,
                    reward_decay=0.9,
                    e_greedy=0.9,
                    replace_target_iter=200,
                    memory_size=2000,
                    output_graph=False
                    )

    env.after(100, update)
    env.mainloop()
    RL.plot_cost()
