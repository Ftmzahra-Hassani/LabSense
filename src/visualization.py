from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


class SignalVisualizer:
    """
    Create and save scientific signal analysis plots.
    """

    def __init__(self, output_dir="outputs/figures"):

        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    def plot_original_signal(self, time, signal):

        fig, ax = plt.subplots(figsize=(11, 5))

        ax.plot(
            time,
            signal,
            color="royalblue",
            linewidth=1.2,
            label="Original Signal"
        )

        ax.set_title("Original Signal - Time Domain")
        ax.set_xlabel("Time (seconds)")
        ax.set_ylabel("Amplitude")

        ax.grid(True, alpha=0.3)
        ax.legend()

        fig.tight_layout()

        fig.savefig(
            self.output_dir / "original_signal.png",
            dpi=300
        )

        plt.close(fig)

    def plot_frequency_spectrum(
        self,
        frequencies,
        amplitudes,
        dominant_frequency
    ):

        fig, ax = plt.subplots(figsize=(11, 5))

        ax.plot(
            frequencies,
            amplitudes,
            color="darkorange",
            linewidth=1.3,
            label="Frequency Spectrum"
        )

        peak_frequency = dominant_frequency["frequency"]
        peak_amplitude = dominant_frequency["amplitude"]

        ax.scatter(
            peak_frequency,
            peak_amplitude,
            color="red",
            s=70,
            label=f"Dominant Frequency: {peak_frequency:.2f} Hz",
            zorder=3
        )

        ax.set_title("Frequency Spectrum - FFT")
        ax.set_xlabel("Frequency (Hz)")
        ax.set_ylabel("Amplitude")

        ax.grid(True, alpha=0.3)
        ax.legend()

        fig.tight_layout()

        fig.savefig(
            self.output_dir / "frequency_spectrum.png",
            dpi=300
        )

        plt.close(fig)

    def plot_filtered_comparison(
        self,
        time,
        original_signal,
        filtered_signal
    ):

        fig, ax = plt.subplots(figsize=(11, 5))

        ax.plot(
            time,
            original_signal,
            color="gray",
            alpha=0.65,
            linewidth=1,
            label="Original Signal"
        )

        ax.plot(
            time,
            filtered_signal,
            color="green",
            linewidth=1.3,
            label="Filtered Signal"
        )

        ax.set_title("Original vs Filtered Signal")
        ax.set_xlabel("Time (seconds)")
        ax.set_ylabel("Amplitude")

        ax.grid(True, alpha=0.3)
        ax.legend()

        fig.tight_layout()

        fig.savefig(
            self.output_dir / "filtered_comparison.png",
            dpi=300
        )

        plt.close(fig)

    def generate_all_plots(
        self,
        results,
        filtered_signal
    ):

        self.plot_original_signal(
            results["time"],
            results["original_signal"]
        )

        self.plot_frequency_spectrum(
            results["frequencies"],
            results["amplitudes"],
            results["dominant_frequency"]
        )

        self.plot_filtered_comparison(
            results["time"],
            results["original_signal"],
            filtered_signal
        )

        print("\nAll visualization files generated successfully!")
        print(f"Output directory: {self.output_dir}")
        print("\n[4] Generating Visualizations...")