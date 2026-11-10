from abc import ABC, abstractmethod

from qiskit_aer.noise import (
    NoiseModel,
    depolarizing_error,
    ReadoutError,
)

from typing import Optional, Dict


class BaseNoiseModel(ABC):
    """Base class for hardware noise models."""

    def __init__(
        self,
        sq: Optional[float] = 0.0,
        tq: Optional[float] = 0.0,
        ideal: Optional[float] = 0.0,
        measure: Optional[float] = 0.0,
        reset: Optional[float] = 0.0,
        crosstalk: Optional[float] = 0.0,
        leakage: Optional[float] = 0.0,
        noisy_gates: Dict[str, float] = {},
    ):
        self.sq = sq
        self.tq = tq
        self.ideal = ideal
        self.measure = measure
        self.reset = reset
        self.crosstalk = crosstalk
        self.leakage = leakage
        self.noisy_gates = noisy_gates

    def build(self) -> NoiseModel:
        """Create and return a Qiskit Aer noise model."""

        noise_model = NoiseModel()

        self._add_single_qubit_error(noise_model)
        self._add_two_qubit_error(noise_model)
        self._add_readout_error(noise_model)
        self._add_idle_error(noise_model)

        return noise_model

    def _add_single_qubit_error(self, noise_model: NoiseModel):
        error = depolarizing_error(
            self.sq,
            1,
        )

        noise_model.add_all_qubit_quantum_error(
            error,
            ["x", "sx", "rz"],
        )

    def _add_two_qubit_error(self, noise_model: NoiseModel):
        error = depolarizing_error(
            self.tq,
            2,
        )

        noise_model.add_all_qubit_quantum_error(
            error,
            ["cx"],
        )

    def _add_readout_error(self, noise_model: NoiseModel):
        error = ReadoutError(
            [
                [self.measure, self.reset],
                [self.reset, self.measure],
            ]
        )

        noise_model.add_all_qubit_readout_error(error)

    def _add_idle_error(self, noise_model: NoiseModel):
        error = depolarizing_error(
            self.idle,
            1,
        )

        noise_model.add_all_qubit_quantum_error(
            error,
            ["id"],
        )