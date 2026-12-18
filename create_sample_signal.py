from pathlib import Path
import numpy as np
import pandas as pd


def generate_signal():

    # Sampling configuration
    sampling_rate = 100
    duration = 10

    time = np.arange(
        0,
        duration,
        1 / sampling_rate
    )

    # Generate two sinusoidal components
    signal_1 = 2.0 * np.sin(2 * np.pi * 5 * time)

    signal_2 = 0.8 * np.sin(2 * np.pi * 15 * time)

    # Generate random noise
    rng = np.random.default_rng(seed=42)

    noise = rng.normal(
        loc=0,
        scale=0.5,
        size=len(time)
    )

    # Combine all components
    signal = signal_1 + signal_2 + noise

    # Create DataFrame
    data = pd.DataFrame({
        "Time_s": time,
        "Signal": signal
    })

    # Save dataset
    output_path = Path("data/raw/signal_data.csv")

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    data.to_csv(
        output_path,
        index=False
    )

    print("Sample signal generated successfully!")
    print(f"Number of samples: {len(data)}")
    print(f"Sampling rate: {sampling_rate} Hz")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    generate_signal()