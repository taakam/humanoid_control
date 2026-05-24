import math
from dataclasses import MISSING

import torch

from isaaclab.envs.mdp.commands.pose_command import UniformPoseCommand
from isaaclab.envs.mdp.commands.commands_cfg import UniformPoseCommandCfg
from isaaclab.utils import configclass


class CircularPoseCommand(UniformPoseCommand):
    """Smooth circular/sinusoidal pose command."""

    cfg: "CircularPoseCommandCfg"

    def __init__(self, cfg: "CircularPoseCommandCfg", env):
        super().__init__(cfg, env)

        self._time = torch.zeros(self.num_envs, device=self.device)

        self._phase = (
            torch.rand(self.num_envs, device=self.device)
            * 2.0
            * math.pi
        )

    def _resample_command(self, env_ids):

        if len(env_ids) == 0:
            return

        self._time[env_ids] = 0.0

        self._phase[env_ids] = (
            torch.rand(len(env_ids), device=self.device)
            * 2.0
            * math.pi
        )

        self._update_circular_command(env_ids)

    def _update_command(self):

        self._time += self._env.step_dt

        env_ids = torch.arange(
            self.num_envs,
            device=self.device,
        )

        self._update_circular_command(env_ids)

    def _update_circular_command(self, env_ids):

        t = self._time[env_ids]

        phase = self._phase[env_ids]

        omega = 2.0 * math.pi * self.cfg.frequency

        x = (
            self.cfg.center[0]
            + self.cfg.radius_x
            * torch.cos(omega * t + phase)
        )

        y = (
            self.cfg.center[1]
            + self.cfg.radius_y
            * torch.sin(omega * t + phase)
        )

        z = (
            self.cfg.center[2]
            + self.cfg.radius_z
            * torch.sin(2.0 * omega * t + phase)
        )

        self.pose_command_b[env_ids, 0] = x
        self.pose_command_b[env_ids, 1] = y
        self.pose_command_b[env_ids, 2] = z

        self.pose_command_b[env_ids, 3] = 0.0
        self.pose_command_b[env_ids, 4] = 1.0
        self.pose_command_b[env_ids, 5] = 0.0
        self.pose_command_b[env_ids, 6] = 0.0

@configclass
class CircularPoseCommandCfg(UniformPoseCommandCfg):

    class_type: type = CircularPoseCommand

    asset_name: str = MISSING

    body_name: str = MISSING

    center: tuple[float, float, float] = (
        0.50,
        0.00,
        0.35,
    )

    radius_x: float = 0.05

    radius_y: float = 0.05

    radius_z: float = 0.00

    frequency: float = 0.03