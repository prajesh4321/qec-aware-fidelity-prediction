from abc import ABC, abstractmethod

from qiskit_aer.noise import (
    NoiseModel,
    depolarizing_error,
    ReadoutError,
    pauli_error
)

from typing import Optional, Dict


class BaseNoiseModel(ABC):
    """Base class for hardware noise models."""

    SINGLE_QUBIT_GATES = [
        "x", "y", "z",
        "h", "s", "sdg",
        "sx", "sxdg",
    ]

    TWO_QUBIT_GATES = [
        "cx", "cz", "swap",
    ]

    def __init__(
        self,
        sq: Optional[float] = 0.0,
        tq: Optional[float] = 0.0,
        idle: Optional[float] = 0.0,
        measure: Optional[float] = 0.0,
        reset: Optional[float] = 0.0,
        crosstalk: Optional[float] = 0.0,
        leakage: Optional[float] = 0.0,
        noisy_gates: Optional[Dict[str, float]] = None,
    ):
        self.sq = sq
        self.tq = tq
        self.idle = idle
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
        self._add_reset_error(noise_model)
        self._add_custom_gate_errors(noise_model)

        return noise_model

    def _add_single_qubit_error(self, noise_model: NoiseModel):
        error = depolarizing_error(
            self.sq,
            1,
        )

        noise_model.add_all_qubit_quantum_error(
            error,
            self.SINGLE_QUBIT_GATES,
        )

    def _add_two_qubit_error(self, noise_model: NoiseModel):
        error = depolarizing_error(
            self.tq,
            2,
        )

        noise_model.add_all_qubit_quantum_error(
            error,
            self.TWO_QUBIT_GATES,
        )

    def _add_readout_error(self, noise_model: NoiseModel):
        error = ReadoutError(
            [
                [1 - self.measure, self.measure],
                [self.measure, 1 - self.measure],
            ]
        )

        noise_model.add_all_qubit_readout_error(error)

    def _add_reset_error(self, noise_model: NoiseModel):
            error = pauli_error([
                ("X", self.reset),
                ("I", 1 - self.reset),
            ])

            noise_model.add_all_qubit_quantum_error(
                error,
                ["reset"],
            )

    def _add_idle_error(self, noise_model: NoiseModel):
        error = depolarizing_error(
            self.idle,
            1,
        )

        noise_model.add_all_qubit_quantum_error(
            error,
            ["id"],
        )

    def _add_custom_gate_errors(self, noise_model):
        """Apply gate-specific error probabilities."""
        if self.noisy_gates:
            for gate, probability in self.noisy_gates.items():

                if gate in self.TWO_QUBIT_GATES:
                    error = depolarizing_error(probability, 2)
                else:
                    error = depolarizing_error(probability, 1)

                noise_model.add_all_qubit_quantum_error(
                    error,
                    [gate],
                )
