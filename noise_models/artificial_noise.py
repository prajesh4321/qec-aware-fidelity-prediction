from .noise import *

class ArtificialNoise(NoiseModel):
    
    @staticmethod
    def SI1000(p: float) -> 'NoiseModel':
        """superconducting inspired noise model"""
        return NoiseModel(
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
    def constant(p: float) -> 'NoiseModel':
        """uniform noise model"""
        return NoiseModel(
            sq=p,
            tq=p,
            idle=p,
            measure=p,
            reset=p
        )

