# Franka Trajectory Tracking with Reinforcement Learning

RL-based end-effector trajectory tracking for a Franka Panda robotic arm using Isaac Lab and PPO.

This project was developed as a reinforcement learning challenge focused on accurate, smooth, and stable Cartesian trajectory tracking over time rather than simple point reaching.

The system trains a Franka Panda arm to follow continuous Cartesian trajectories while maintaining smooth motion and robustness to uncertainty.

---

# Features

- Franka Panda robot in Isaac Lab
- Continuous Cartesian trajectory tracking
- PPO reinforcement learning
- Custom circular trajectory generator
- Position + orientation tracking
- Observation noise for robustness
- Smoothness-aware reward shaping
- Stable tracking with low jitter
- Modular Isaac Lab task structure

---

# Challenge Requirements Coverage

## Standard simulated arm
- Franka Panda arm provided through Isaac Lab assets.

## Time-varying Cartesian trajectory
- Custom circular Cartesian end-effector trajectory generator implemented through a custom command class.

## Reinforcement learning
- PPO training using the Isaac Lab RL framework (`rsl_rl`).

## Smooth and stable motion
- Action-rate penalties and joint-velocity penalties included in the reward function to reduce jitter and unstable movements.

## Source of uncertainty
- Observation noise enabled through Isaac Lab observation corruption mechanisms.

## Orientation tracking
- End-effector orientation tracking reward included alongside position tracking.

---

# Environment Design

The environment is based on Isaac Lab’s manager-based manipulation framework and extends the standard reach task into a continuous trajectory tracking task.

## Observation Space

Policy observations include:

- Relative joint positions
- Relative joint velocities
- Desired Cartesian pose command
- Previous action

Observation corruption/noise is enabled to improve robustness and reduce overfitting to ideal simulator states.

---

## Action Space

The policy outputs joint position targets for the Franka Panda arm:

```python
JointPositionActionCfg(
    asset_name="robot",
    joint_names=["panda_joint.*"],
    scale=0.5,
    use_default_offset=True
)
```

Joint position control was selected because it provides:

- stable low-level control,
- smooth trajectories,
- easier PPO optimization compared to torque control.

---

# Trajectory Representation

The desired end-effector trajectory is represented directly in Cartesian space.

A custom command generator creates a continuous circular trajectory using sinusoidal motion:

```python
x = center_x + radius_x * cos(ωt)
y = center_y + radius_y * sin(ωt)
z = center_z
```

The trajectory parameters include:

- configurable center,
- configurable radii,
- configurable frequency.

This representation was chosen because:

- it creates smooth continuous motion,
- it is easy to evaluate visually,
- it provides a meaningful trajectory tracking benchmark.

---

# Reward Design

The reward function combines tracking accuracy with motion smoothness.

## Position Tracking Reward

Primary objective:

- minimize Cartesian end-effector position error.

## Fine-Grained Position Reward

Additional close-range reward shaping improves precision once the arm approaches the target trajectory.

## Orientation Tracking Reward

Orientation alignment reward encourages consistent end-effector orientation during motion.

## Smoothness Penalties

### Action Rate Penalty

Penalizes large changes between consecutive actions:

- reduces jitter,
- improves motion smoothness.

### Joint Velocity Penalty

Penalizes excessive joint velocities:

- improves stability,
- encourages smoother motion.

---

# Design Choices and Tradeoffs

## Why PPO?

PPO was selected because:

- it is stable,
- widely used in robotics RL,
- integrates directly with Isaac Lab,
- performs well for continuous control tasks.

---

## Why Joint Position Control?

Joint position control provides significantly more stable learning than direct torque control for this task.

The tradeoff is reduced low-level physical realism compared to torque policies.

---

## Why Cartesian Commands?

The task objective is naturally defined in Cartesian space:

- easier trajectory specification,
- easier evaluation,
- more intuitive interpretation.

---

## Why Smoothness Penalties?

Without smoothness penalties, the policy achieved tracking but produced unstable and jittery motion.

Adding:

- action-rate penalties,
- joint-velocity penalties,

significantly improved trajectory smoothness.

---

## Why Observation Noise?

Observation corruption was added to improve robustness and reduce dependence on ideal simulator states.

This encourages policies that generalize better under imperfect sensing conditions.

---

# Training

Training uses PPO through the Isaac Lab `rsl_rl` integration.

Example training command:

```bash
python scripts/rsl_rl/train.py \
    --task Template-Franka-Trajectory-Tracking-v0
```

---

# Running the Environment

## List available tasks

```bash
python scripts/list_envs.py
```

---

## Run random agent

```bash
python scripts/random_agent.py \
    --task Template-Franka-Trajectory-Tracking-v0
```

---

## Train PPO policy

```bash
python scripts/rsl_rl/train.py \
    --task Template-Franka-Trajectory-Tracking-v0
```

---

# Evaluation Metrics

Tracking performance was evaluated using:

- Cartesian end-effector position error
- End-effector orientation error
- Motion smoothness
- Visual trajectory stability

Example final training metrics:

```text
Position error: ~0.02–0.04 m
Orientation error: ~0.03–0.06 rad
```

The trained policy successfully tracks continuous trajectories with smooth and stable motion over full episodes.

---

# Results

## Example Tracking Video

https://drive.google.com/file/d/1WPCOeVLpgXA7BklikHsgE9vtgFadv4TY/view?usp=sharing

---

## Example Training Curves

### Position Tracking

![Position Tracking](assets/tracking_reward.png)

### Orientation Tracking

![Orientation Tracking](assets/orientation_reward.png)

### Motion Smoothness

![Action Rate](assets/smoothness_action_rate.png)

![Joint Velocity](assets/smoothness_joint_vel.png)

# Repository Structure

```text
franka_trajectory_tracking/
│
├── scripts/
├── source/
│   └── franka_trajectory_tracking/
│       └── franka_trajectory_tracking/
│           └── tasks/
│               └── manager_based/
│                   └── franka_trajectory_tracking/
│
├── outputs/
├── logs/
├── README.md
└── setup.py
```

---

# Installation

## 1. Install Isaac Lab

Follow the official Isaac Lab installation guide:

https://isaac-sim.github.io/IsaacLab/main/source/setup/installation/index.html

---

## 2. Clone this repository

```bash
git clone https://github.com/taakam/humanoid_control.git
```

---

## 3. Install the extension

Using the Isaac Lab Python environment:

```bash
python -m pip install -e source/franka_trajectory_tracking
```

---

# Future Improvements

- Figure-eight trajectories
- Dynamic trajectory switching
- Control delay robustness
- Domain randomization
- Multi-trajectory curriculum learning
- Real robot transfer
- Vision-based trajectory tracking

---

# Technologies

- Isaac Lab
- Isaac Sim
- PyTorch
- PPO (`rsl_rl`)
- Python

---

# License

MIT License
