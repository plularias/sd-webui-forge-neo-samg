from __future__ import annotations

import gradio as gr

from lib_samg.core import build_samg_cfg_function
from modules import script_callbacks
from modules import scripts as scripts_api
from modules.infotext_utils import PasteField
from modules.processing import StableDiffusionProcessing
from modules.ui_components import InputAccordion

XYZ_ENABLE_LABEL = "[SAMG] Enable"
XYZ_OMEGA_MIN_LABEL = "[SAMG] Omega Min"
XYZ_OMEGA_MAX_LABEL = "[SAMG] Omega Max"


def _coerce_bool(value) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "on"}
    return bool(value)


def _register_xyz_options() -> None:
    try:
        import scripts.xyz_grid as xyz_grid
    except Exception:
        return

    existing_labels = {option.label for option in xyz_grid.axis_options}
    axis_options = []

    if XYZ_ENABLE_LABEL not in existing_labels:
        axis_options.append(
            xyz_grid.AxisOption(
                XYZ_ENABLE_LABEL,
                str,
                xyz_grid.apply_field("samg_enabled"),
                choices=lambda: ["True", "False"],
            )
        )

    if XYZ_OMEGA_MIN_LABEL not in existing_labels:
        axis_options.append(
            xyz_grid.AxisOption(
                XYZ_OMEGA_MIN_LABEL,
                float,
                xyz_grid.apply_field("samg_omega_min"),
            )
        )

    if XYZ_OMEGA_MAX_LABEL not in existing_labels:
        axis_options.append(
            xyz_grid.AxisOption(
                XYZ_OMEGA_MAX_LABEL,
                float,
                xyz_grid.apply_field("samg_omega_max"),
            )
        )

    if axis_options:
        xyz_grid.axis_options.extend(axis_options)


class SAMGForForge(scripts_api.ScriptBuiltinUI):
    sorting_priority = 260505001

    def title(self):
        return "SAMG (Spatial Adaptive Multi Guidance)"

    def show(self, is_img2img):
        return scripts_api.AlwaysVisible

    def ui(self, *args, **kwargs):
        with InputAccordion(False, label=self.title(), elem_id=self.elem_id("samg")) as enabled:
            with gr.Row():
                omega_min = gr.Slider(
                    label="ω_min",
                    minimum=0.0,
                    maximum=20.0,
                    step=0.1,
                    value=1.5,
                )
                omega_max = gr.Slider(
                    label="ω_max",
                    minimum=0.0,
                    maximum=30.0,
                    step=0.1,
                    value=5.0,
                )

        self.infotext_fields = [
            PasteField(enabled, "SAMG Enabled"),
            PasteField(omega_min, "SAMG Min"),
            PasteField(omega_max, "SAMG Max"),
        ]

        return [enabled, omega_min, omega_max]

    def process_before_every_sampling(
        self,
        p: StableDiffusionProcessing,
        enabled: bool,
        omega_min: float,
        omega_max: float,
        **kwargs,
    ):
        enabled = _coerce_bool(getattr(p, "samg_enabled", enabled))
        omega_min = float(getattr(p, "samg_omega_min", omega_min))
        omega_max = float(getattr(p, "samg_omega_max", omega_max))

        has_xyz_override = any(
            hasattr(p, attr_name)
            for attr_name in ("samg_enabled", "samg_omega_min", "samg_omega_max")
        )

        if enabled or has_xyz_override:
            p.extra_generation_params.update(
                {
                    "SAMG Enabled": enabled,
                    "SAMG Min": omega_min,
                    "SAMG Max": omega_max,
                }
            )

        if not enabled:
            return

        unet = p.sd_model.forge_objects.unet.clone()
        unet.set_model_sampler_cfg_function(
            build_samg_cfg_function(omega_min=omega_min, omega_max=omega_max),
            disable_cfg1_optimization=True,
        )
        p.sd_model.forge_objects.unet = unet


script_callbacks.on_before_ui(_register_xyz_options)
