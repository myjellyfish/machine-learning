# 走迷宫强化学习对比实验

本目录整理了 Q-learning、Sarsa、DQN 三种（外加 Sarsa(λ)）强化学习方法在同一个走迷宫任务上的实现与对比。

迷宫为一个 4×4 的网格环境：

- 红色方块：智能体（起点）
- 黑色方块：陷阱（踩到得 -1 分并结束）
- 黄色圆圈：终点（到达得 +1 分并结束）
- 其余位置：空地（得 0 分）

## 目录结构

```
q_learning/       Q-learning 走迷宫
sarsa/            Sarsa 走迷宫
sarsa_lambda/     Sarsa(λ)（资格迹）走迷宫
dqn/              DQN（深度 Q 网络）走迷宫
```

每个文件夹内均包含：

| 文件 | 作用 |
| --- | --- |
| `maze_env.py` | 迷宫环境（基于 tkinter） |
| `RL_brain.py` | 强化学习算法主体 |
| `test.py` | 训练入口 |

## 方法对比

| 方法 | 更新目标 | 特点 |
| --- | --- | --- |
| Q-learning | `max Q(s', a')` | 异策略，更偏向选择最优路径 |
| Sarsa | `Q(s', a')`（实际选择的动作） | 同策略，行为更保守、更安全 |
| Sarsa(λ) | 同 Sarsa，加资格迹 | 加快信用分配、学习更快 |
| DQN | 神经网络拟合 Q 值 | 用深度网络处理状态，适合状态空间大的场景 |

## 运行方式

先安装依赖：

```bash
pip install -r requirements.txt
```

Q-learning / Sarsa / Sarsa(λ) 只需 NumPy、pandas 即可运行，DQN 额外需要 TensorFlow：

```bash
python q_learning/test.py
python sarsa/test.py
python sarsa_lambda/test.py
python dqn/test.py
```

运行时会弹出迷宫窗口，可以看到智能体逐渐学会避开陷阱并到达终点。
