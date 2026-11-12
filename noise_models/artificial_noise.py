from noise_models.base_noise_model import BaseNoiseModel


class ArtificialNoise(BaseNoiseModel):
    
    @staticmethod
    def SI1000(p: float) -> 'BaseNoiseModel':
        """superconducting inspired noise model"""
        return BaseNoiseModel(
            sq=p / 10,
            tq = p,
            idle=p / 10,
            measure=2 * p,
            reset=2 * p,
            noisy_gates={
                "CZ": p,
                "R": 2 * p,
                "M": 5 * p,
            },
        )
    
    @staticmethod
    def constant(p: float) -> 'BaseNoiseModel':
        """uniform noise model"""
        return BaseNoiseModel(
            sq=p,
            tq=p,
            idle=p,
            measure=p,
            reset=p
        )

