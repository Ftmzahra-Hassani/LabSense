import numpy as np
import matplotlib

matplotlib.use("Agg")

from src.visualization import SignalVisualizer


def test_generate_all_plots_creates_images(tmp_path):

    # Create sample signal
    sampling_rate = 100
    time = np.arange(1000) / sampling_rate

    signal = np.sin(2 * np.pi * 5 * time)
    filtered_signal = signal.copy()

    # Create sample analysis results
    frequencies = np.fft.rfftfreq(
        len(signal),
        d=1 / sampling_rate
    )

    amplitudes = np.abs(
        np.fft.rfft(signal)
    ) * 2 / len(signal)

    results = {
        "time": time,
        "original_signal": signal,
        "sampling_rate": sampling_rate,
        "frequencies": frequencies,
        "amplitudes": amplitudes,
        "dominant_frequency": {
            "frequency": 5.0,
            "amplitude": 1.0
        }
    }

    # Create temporary output directory
    output_dir = tmp_path / "figures"

    visualizer = SignalVisualizer(
        output_dir=output_dir
    )

    # Generate all plots
    visualizer.generate_all_plots(
        results,
        filtered_signal
    )

    # Check generated image files
    expected_files = [
        "original_signal.png",
        "frequency_spectrum.png",
        "filtered_comparison.png"
    ]

    for filename in expected_files:

        image_path = output_dir / filename

        assert image_path.exists()
        assert image_path.stat().st_size > 0