from .base_noise_model import BaseNoiseModel


class WillowNoiseModel(BaseNoiseModel):
    """Noise model for Google Willow."""

    def __init__(self):
        super().__init__(
            sq=6.2e-4,
            tq=2.8e-3,
            measure=3.2e-3,
            reset=5.3e-3,
            idle=9.0e-3,
            crosstalk=5.5e-4,
            leakage=2.5e-4,
        )