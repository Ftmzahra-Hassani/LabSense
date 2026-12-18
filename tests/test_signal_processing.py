import numpy as np
import pandas as pd
import pytest

from src.signal_processing import (
    SignalProcessor,
    SignalProcessingError
)


@pytest.fixture
def processor():
    return SignalProcessor()


@pytest.fixture
def sample_data():
    sampling_rate = 100
    time = np.arange(1000) / sampling_rate

    signal = (
        2 * np.sin(2 * np.pi * 5 * time)
        + 0.5 * np.sin(2 * np.pi * 15 * time)
    )

    return pd.DataFrame({
        "Time_s": time,
        "Signal": signal
    })


def test_validate_valid_signal(processor, sample_data):
    time, signal = processor.validate_signal(
        sample_data,
        "Time_s",
        "Signal"
    )

    assert len(time) == 1000
    assert len(signal) == 1000


def test_validate_missing_column(processor):
    data = pd.DataFrame({
        "Time_s": [0, 0.1, 0.2, 0.3]
    })

    with pytest.raises(SignalProcessingError):
        processor.validate_signal(data, "Time_s", "Signal")


def test_validate_non_numeric_signal(processor):
    data = pd.DataFrame({
        "Time_s": [0, 0.1, 0.2, 0.3],
        "Signal": ["a", "b", "c", "d"]
    })

    with pytest.raises(SignalProcessingError):
        processor.validate_signal(data, "Time_s", "Signal")


def test_validate_non_increasing_time(processor):
    data = pd.DataFrame({
        "Time_s": [0, 0.1, 0.1, 0.3],
        "Signal": [1, 2, 3, 4]
    })

    with pytest.raises(SignalProcessingError):
        processor.validate_signal(data, "Time_s", "Signal")


def test_calculate_sampling_rate(processor):
    time = np.arange(100) / 100

    sampling_rate = processor.calculate_sampling_rate(time)

    assert sampling_rate == pytest.approx(100)


def test_perform_fft(processor):
    sampling_rate = 100
    time = np.arange(1000) / sampling_rate

    signal = np.sin(2 * np.pi * 5 * time)

    frequencies, amplitudes = processor.perform_fft(
        signal,
        sampling_rate
    )

    peak_frequency = frequencies[np.argmax(amplitudes)]

    assert peak_frequency == pytest.approx(5)
    assert amplitudes[np.argmax(amplitudes)] == pytest.approx(1, abs=0.01)


def test_find_dominant_frequency(processor):
    frequencies = np.array([0, 1, 2, 3, 4])
    amplitudes = np.array([0, 0.2, 1.5, 0.4, 0.1])

    result = processor.find_dominant_frequency(
        frequencies,
        amplitudes
    )

    assert result["frequency"] == 2
    assert result["amplitude"] == 1.5


def test_apply_lowpass_filter(processor):
    sampling_rate = 100
    time = np.arange(1000) / sampling_rate

    low_frequency = np.sin(2 * np.pi * 5 * time)
    high_frequency = np.sin(2 * np.pi * 20 * time)

    signal = low_frequency + high_frequency

    filtered = processor.apply_filter(
        signal,
        sampling_rate,
        cutoff=10,
        filter_type="lowpass"
    )

    error_before = np.std(signal - low_frequency)
    error_after = np.std(filtered - low_frequency)

    assert error_after < error_before


def test_apply_filter_invalid_type(processor):
    signal = np.sin(np.arange(100))

    with pytest.raises(SignalProcessingError):
        processor.apply_filter(
            signal,
            sampling_rate=100,
            cutoff=10,
            filter_type="invalid"
        )


def test_analyze_signal(processor, sample_data):
    results = processor.analyze_signal(sample_data)

    assert results["sampling_rate"] == pytest.approx(100)
    assert results["dominant_frequency"]["frequency"] == pytest.approx(5)
    assert "frequencies" in results
    assert "amplitudes" in results