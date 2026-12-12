from maze_env import Maze
from RL_brain import QLearningTable

def update():
    for episode in range(100):
        observation = env.reset()

        while True:
            env.render()#fresh environment

            action = RL.choose_action(str(observation))

            observation_, reward, done = env.step(action)#take action and get next observation and reward

            RL.learn(str(observation), action, reward, str(observation_))#learn from this transition

            observation = observation_

            if done:
                break
    #end of game
    print("game over")
if __name__ == "__main__":
    env = Maze()
    RL = QLearningTable(actions=list(range(env.n_actions)))

    env.after(100, update)
    env.mainloop()
