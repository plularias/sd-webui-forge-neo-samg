from __future__ import annotations

import torch

SAMG_NUMERICAL_TAU = 1e-8


@torch.inference_mode()
def samg_cfg_function(args: dict, omega_min: float, omega_max: float) -> torch.Tensor:
    noise_pred_uncond = args["uncond"]
    noise_pred_text = args["cond"]

    delta_epsilon = noise_pred_text - noise_pred_uncond
    energy = delta_epsilon.square().mean(dim=1, keepdim=True)

    energy_min = energy.amin(dim=(2, 3), keepdim=True)
    energy_max = energy.amax(dim=(2, 3), keepdim=True)
    energy_normalized = (energy - energy_min) / (energy_max - energy_min + SAMG_NUMERICAL_TAU)

    omega_map = omega_max - energy_normalized * (omega_max - omega_min)
    return noise_pred_uncond + omega_map * delta_epsilon


def build_samg_cfg_function(omega_min: float, omega_max: float):
    @torch.inference_mode()
    def sampler_cfg(args: dict) -> torch.Tensor:
        return samg_cfg_function(args, omega_min=omega_min, omega_max=omega_max)

    return sampler_cfg
