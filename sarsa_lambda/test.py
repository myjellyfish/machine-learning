from maze_env import Maze
from RL_brain import SarsaTable


def update():
    for episode in range(100):
        observation = env.reset()
        action = RL.choose_action(str(observation))

        while True:
            RL.eligibility_trace *= 0
            env.render()

            observation_, reward, done = env.step(action)

            if done:
                action_ = None
            else:
                action_ = RL.choose_action(str(observation_))

            RL.learn(str(observation), action, reward, str(observation_), action_)

            observation = observation_
            action = action_

            if done:
                break
    print("game over")


if __name__ == "__main__":
    env = Maze()
    RL = SarsaTable(actions=list(range(env.n_actions)))

    env.after(100, update)
    env.mainloop()
