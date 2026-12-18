LabSense

Scientific Data Analysis and Signal Processing Toolkit

LabSense is a Python-based scientific data analysis toolkit designed to load, validate, process, analyze, and visualize experimental datasets and digital signals.

The project combines scientific computing, signal processing, data analysis, and automated testing in a modular Python application.

Key Features

- Data Loading: Import CSV and Excel datasets.
- Data Validation: Detect missing values, invalid data, and structural issues.
- Statistical Analysis: Generate descriptive statistics.
- Signal Processing: Perform FFT-based frequency analysis.
- Signal Filtering: Apply Butterworth low-pass, high-pass, and band-pass filters.
- Data Visualization: Generate scientific plots using Matplotlib.
- Automated Testing: Validate application functionality using Pytest.

Visual Results

LabSense generates scientific visualizations to help interpret signal behavior and frequency components.

1. Original Signal

Displays the signal amplitude over time.

"Original Signal" (outputs/figures/original_signal.png)

2. Frequency Spectrum

Displays the frequency components identified through Fast Fourier Transform (FFT), highlighting the dominant frequency.

"Frequency Spectrum" (outputs/figures/frequency_spectrum.png)

3. Original vs. Filtered Signal

Compares the original signal with its filtered version using a Butterworth low-pass filter.

"Filtered Signal Comparison" (outputs/figures/filtered_comparison.png)

Visual Results

1. Original Signal

"Original Signal" (outputs/figures/original_signal.png)

2. Frequency Spectrum

"Frequency Spectrum" (outputs/figures/frequency_spectrum.png)

3. Filtered Signal Comparison

"Filtered Signal Comparison" (outputs/figures/filtered_comparison.png)

Technologies Used

- Python
- NumPy
- Pandas
- SciPy
- Matplotlib
- OpenPyXL
- Pytest

Project Structure

LabSense/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── outputs/
│   └── figures/
│
├── src/
│   ├── data_loader.py
│   ├── data_cleaner.py
│   ├── statistics.py
│   ├── signal_processing.py
│   └── visualization.py
│
├── tests/
│   ├── test_data_loader.py
│   ├── test_signal_processing.py
│   └── test_visualization.py
│
├── analyze_signal.py
├── create_sample_signal.py
├── requirements.txt
└── README.md

Installation

Clone the repository:

git clone https://github.com/Ftmzahra-hassani/LabSense.git
cd LabSense

Install the required dependencies:

pip install -r requirements.txt

Usage

Generate sample signal data:

python create_sample_signal.py

Run signal analysis:

python analyze_signal.py

The generated visualizations will be saved in:

outputs/figures/

Testing

Run all automated tests:

python -m pytest -v

The current test suite contains 16 tests covering data loading, signal processing, and visualization.

Project Goals

LabSense is developed as a modular scientific computing project, with an emphasis on reliable data handling, numerical analysis, signal processing, and reproducible results.

---

Project: LabSense
Language: Python
Category: Scientific Computing | Data Analysis | Signal Processing
