import numpy as np
import pandas as pd

from scipy.signal import butter, sosfiltfilt, find_peaks


class SignalProcessingError(Exception):
    """Custom exception for signal processing errors."""
    pass


class SignalProcessor:
    """
    Performs signal processing and frequency analysis.
    """

    def validate_signal(self, data, time_column, signal_column):

        required_columns = [time_column, signal_column]

        for column in required_columns:

            if column not in data.columns:
                raise SignalProcessingError(
                    f"Column not found: {column}"
                )

            if not pd.api.types.is_numeric_dtype(data[column]):
                raise SignalProcessingError(
                    f"Column must be numerical: {column}"
                )

        if len(data) < 4:
            raise SignalProcessingError(
                "At least 4 samples are required."
            )

        values = data[required_columns].to_numpy(dtype=float)

        if not np.isfinite(values).all():
            raise SignalProcessingError(
                "Signal contains missing or infinite values."
            )

        time = data[time_column].to_numpy(dtype=float)

        differences = np.diff(time)

        if np.any(differences <= 0):
            raise SignalProcessingError(
                "Time values must be strictly increasing."
            )

        time_steps = np.median(differences)

        if not np.allclose(
            differences,
            time_steps,
            rtol=1e-3,
            atol=1e-9
        ):
            raise SignalProcessingError(
                "Time intervals are not uniformly spaced."
            )

        return time, data[signal_column].to_numpy(dtype=float)

    def calculate_sampling_rate(self, time):
        """
        Calculate sampling frequency from time values.
        """

        time_steps = np.diff(time)

        if len(time_steps) == 0:
            raise SignalProcessingError(
                "Not enough time samples."
            )

        return float(1 / np.median(time_steps))

    def perform_fft(self, signal, sampling_rate):
        """
        Calculate the single-sided amplitude spectrum.
        """

        signal = np.asarray(signal, dtype=float)

        if len(signal) < 2:
            raise SignalProcessingError(
                "At least 2 samples are required for FFT."
            )

        if not np.isfinite(signal).all():
            raise SignalProcessingError(
                "Signal contains invalid values."
            )

        if not np.isfinite(sampling_rate) or sampling_rate <= 0:
            raise SignalProcessingError(
                "Sampling rate must be positive."
            )

        # Remove the DC component
        signal = signal - np.mean(signal)

        sample_count = len(signal)

        # Apply Hann window
        window = np.hanning(sample_count)

        # Perform FFT
        fft_values = np.fft.rfft(signal * window)

        frequencies = np.fft.rfftfreq(
            sample_count,
            d=1 / sampling_rate
        )

        # Calculate amplitude spectrum
        amplitudes = (
            np.abs(fft_values) * 2 / np.sum(window)
        )

        # Correct DC and Nyquist components
        amplitudes[0] /= 2

        if sample_count % 2 == 0:
            amplitudes[-1] /= 2

        return frequencies, amplitudes

    def find_dominant_frequency(self, frequencies, amplitudes):
        """
        Identify the strongest frequency component.
        """

        if len(frequencies) < 2:
            raise SignalProcessingError(
                "Frequency spectrum is too short."
            )

        # Exclude zero frequency
        valid_amplitudes = amplitudes.copy()
        valid_amplitudes[0] = 0

        peak_index = np.argmax(valid_amplitudes)

        return {
            "frequency": float(frequencies[peak_index]),
            "amplitude": float(amplitudes[peak_index])
        }
    def apply_filter(
        self,
        signal,
        sampling_rate,
        cutoff,
        filter_type="lowpass",
        order=4
    ):
        """
        Apply Butterworth digital filters.

        Supported filter types:
        - lowpass
        - highpass
        - bandpass
        """

        signal = np.asarray(signal, dtype=float)

        if not np.isfinite(signal).all():
            raise SignalProcessingError(
                "Signal contains invalid values."
            )

        if sampling_rate <= 0:
            raise SignalProcessingError(
                "Sampling rate must be positive."
            )

        nyquist = sampling_rate / 2

        if filter_type not in {
            "lowpass",
            "highpass",
            "bandpass"
        }:
            raise SignalProcessingError(
                "Unsupported filter type."
            )

        if filter_type == "bandpass":

            if not isinstance(cutoff, (list, tuple)) or len(cutoff) != 2:
                raise SignalProcessingError(
                    "Bandpass requires two cutoff frequencies."
                )

            if not 0 < cutoff[0] < cutoff[1] < nyquist:
                raise SignalProcessingError(
                    "Invalid bandpass cutoff frequencies."
                )

            normalized_cutoff = [
                cutoff[0] / nyquist,
                cutoff[1] / nyquist
            ]

        else:

            if not isinstance(cutoff, (int, float)):
                raise SignalProcessingError(
                    "Cutoff must be a number."
                )

            if not 0 < cutoff < nyquist:
                raise SignalProcessingError(
                    "Cutoff must be between 0 and Nyquist frequency."
                )

            normalized_cutoff = cutoff / nyquist

        if order < 1:
            raise SignalProcessingError(
                "Filter order must be at least 1."
            )

        if len(signal) < 3 * (2 * order + 1):
            raise SignalProcessingError(
                "Signal is too short for the selected filter."
            )

        try:

            sos = butter(
                order,
                normalized_cutoff,
                btype=filter_type,
                output="sos"
            )

            filtered_signal = sosfiltfilt(
                sos,
                signal
            )

            return filtered_signal

        except ValueError as error:

            raise SignalProcessingError(
                f"Filtering failed: {error}"
            )

    def analyze_signal(self, data,time_column="Time_s",signal_column="Signal"):
        """
        Perform complete signal analysis.
        """

        time, signal = self.validate_signal(
            data,
            time_column,
            signal_column
        )

        sampling_rate = self.calculate_sampling_rate(time)

        frequencies, amplitudes = self.perform_fft(
            signal,
            sampling_rate
        )

        dominant_frequency = self.find_dominant_frequency(
            frequencies,
            amplitudes
        )

        return {
            "time": time,
            "original_signal": signal,
            "sampling_rate": sampling_rate,
            "frequencies": frequencies,
            "amplitudes": amplitudes,
            "dominant_frequency": dominant_frequency
        }