from .base_noise_model import BaseNoiseModel


class ApolloNoiseModel(BaseNoiseModel):
    """Noise model for Apollo."""

    def __init__(self):
        super().__init__(
            sq=8e-6,
            tq=1.4e-4,
            measure=0.9e-4,
            reset=0.43e-4,
            idle=5.3e-5,
            crosstalk=6.3e-7,
            leakage=4.3e-5,
        )