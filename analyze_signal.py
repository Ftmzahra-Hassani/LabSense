from pathlib import Path

from src.data_loader import DataLoader
from src.signal_processing import SignalProcessor
from src.visualization import SignalVisualizer


def main():

    # Define project paths
    BASE_DIR = Path(__file__).resolve().parent
    DATA_PATH = BASE_DIR / "data" / "raw" / "signal_data.csv"

    print("=" * 50)
    print("LabSense - Signal Analysis")
    print("=" * 50)

    # Step 1: Load dataset
    print("\n[1] Loading signal data...")

    loader = DataLoader()
    data = loader.load_file(DATA_PATH)

    print(f"Loaded {len(data)} samples successfully.")

    # Step 2: Analyze signal
    print("\n[2] Processing signal...")

    processor = SignalProcessor()
    results = processor.analyze_signal(data)

    # Step 3: Display results
    print("\n[3] Analysis Results")
    print("-" * 50)

    print(f"Sampling Rate: {results['sampling_rate']:.2f} Hz")

    print(
        f"Dominant Frequency: "
        f"{results['dominant_frequency']['frequency']:.2f} Hz"
    )

    print(
        f"Amplitude: "
        f"{results['dominant_frequency']['amplitude']:.4f}"
    )

    # Step 4: Generate visualizations
    print("\n[4] Generating Visualizations...")

    filtered_signal = processor.apply_filter(
        results["original_signal"],
        sampling_rate=results["sampling_rate"],
        cutoff=10,
        filter_type="lowpass"
    )

    visualizer = SignalVisualizer(
        output_dir=BASE_DIR / "outputs" / "figures"
    )

    visualizer.generate_all_plots(
        results,
        filtered_signal
    )

    print("\nAnalysis completed successfully!")


if __name__ == "__main__":
    main()