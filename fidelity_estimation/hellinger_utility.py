from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from noise_models.base_noise_model import BaseNoiseModel

def build_ghz_circuit(n_qubits=5):
    qc = QuantumCircuit(n_qubits, n_qubits)

    qc.h(0)
    for i in range(n_qubits - 1):
        qc.cx(i, i + 1)

    qc.measure(range(n_qubits), range(n_qubits))
    return qc

def find_hellinger_distance(p_counts, q_counts, shots_p=None, shots_q=None):
    """Compute Hellinger distance between two count dictionaries."""
    shots_p = shots_p or sum(p_counts.values())
    shots_q = shots_q or sum(q_counts.values())

    keys = set(p_counts.keys()).union(q_counts.keys())

    total = 0.0
    for key in keys:
        p = p_counts.get(key, 0) / shots_p
        q = q_counts.get(key, 0) / shots_q
        total += (p**0.5 - q**0.5) ** 2

    return (total ** 0.5) / (2 ** 0.5)

def count_1q_2q_gates(circuit):
    """Return 1-qubit and 2-qubit gate counts, excluding measurement."""
    one_q = 0
    two_q = 0

    for inst, qargs, _ in circuit.data:
        if inst.name == "measure":
            continue

        if len(qargs) == 1:
            one_q += 1
        elif len(qargs) == 2:
            two_q += 1

    return one_q, two_q

def noisy_simulator(circuit:QuantumCircuit, noise_model_type:BaseNoiseModel, shots:int):
    noise_model = None
    if noise_model_type != None:
        noise_model = noise_model_type.build()
    sim_noisy_backend = AerSimulator(noise_model=noise_model)
    transpiled_circuit = transpile(circuit, sim_noisy_backend)
    sim_job = sim_noisy_backend.run(transpiled_circuit, shots=shots)
    sim_result = sim_job.result()
    sim_counts = sim_result.get_counts()
    return sim_counts

