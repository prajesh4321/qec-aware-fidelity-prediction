import os
import matplotlib.pyplot as plt

from fidelity_estimation.hellinger_utility import (
    build_ghz_circuit,
    find_hellinger_distance,
    noisy_simulator,
)
from noise_models.apollo_noise_model import ApolloNoiseModel
from noise_models.artificial_noise import ArtificialNoise
from noise_models.willow_noise_model import WillowNoiseModel


def _get_colors(n):
    """Return n distinct colors, auto-generated from a colormap."""
    cmap = plt.get_cmap("tab10" if n <= 10 else "tab20" if n <= 20 else "hsv")
    if n <= 20:
        return [cmap(i) for i in range(n)]
    return [cmap(i / n) for i in range(n)]

def get_artificial_noise(label_name, physical_error):
    """Return artificial noise type based on label name."""
    if label_name == "SI1000":
        return ArtificialNoise.SI1000(physical_error)
    elif label_name == "uniform":
        return ArtificialNoise.constant(physical_error)
    else:
        return None

def hellinger_vs_physical_error(circuit, artificial_noise_label, physical_error_rates, shots, ideal_counts):
    """Hellinger distance of artifical noise at each physical error rate."""
    return [
        find_hellinger_distance(
            noisy_simulator(circuit, get_artificial_noise(artificial_noise_label, p), shots),
            ideal_counts,
        )
        for p in physical_error_rates
    ]


def hellinger_for_noise_model(circuit, noise_model, shots, ideal_counts):
    """Hellinger distance for a single hardware noise model."""
    noisy_counts = noisy_simulator(circuit, noise_model, shots)
    return find_hellinger_distance(noisy_counts, ideal_counts)


def generate_complete_plot(
    qubits_size,
    physical_error_rates,
    noise_models,          # dict: {label: noise_model}
    shots,
    artificial_noise_label="SI1000", # SI1000, uniform
    x_attr="tq",           # attribute on each model used as its x position
    output_dir="plots",
):
    circuit = build_ghz_circuit(qubits_size)

    # Ideal (noise-free) counts computed once and reused everywhere
    ideal_counts = noisy_simulator(circuit, None, shots)

    # One color per label (artificial + each hardware model), auto-generated
    labels = [artificial_noise_label, *noise_models.keys()]
    colors = dict(zip(labels, _get_colors(len(labels))))

    fig, ax = plt.subplots(figsize=(9, 5))

    hellinger_distances = hellinger_vs_physical_error(
        circuit, artificial_noise_label, physical_error_rates, shots, ideal_counts
    )
    ax.plot(
        physical_error_rates,
        hellinger_distances,
        marker="o",
        linewidth=1,
        markersize=5,
        color=colors[artificial_noise_label],
        label=artificial_noise_label,
    )

    # Hardware noise models, all drawn on the SAME axes
    for label, model in noise_models.items():
        d = hellinger_for_noise_model(circuit, model, shots, ideal_counts)
        ax.scatter(
            getattr(model, x_attr),
            d,
            marker="o",
            s=100,
            color=colors[label],
            zorder=3,
            label=label,
        )

    ax.set_xlabel("Physical error rate")
    ax.set_ylabel("Hellinger distance")
    ax.set_title(f"GHZ {qubits_size} Circuit: Hellinger Distance vs Physical Error Rate")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(
        output_dir, f"ghz_{qubits_size}_hellinger_distance_vs_physical_error_rate.jpg"
    )
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return path


if __name__ == "__main__":
    generate_complete_plot(
        qubits_size=11,
        physical_error_rates=[0, 0.001, 0.002, 0.003, 0.004, 0.005, 0.006, 0.007, 0.008, 0.01],
        noise_models={
            "Willow": WillowNoiseModel(),
            "Apollo": ApolloNoiseModel(),
        },
        shots=10_000,
        artificial_noise_label="SI1000",
    )