import pandas as pd
import pytest

from src.data_loader import DataLoader, DataLoadError


@pytest.fixture
def loader():
    return DataLoader()


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "Time": [0.0, 0.1, 0.2, 0.3],
        "Signal": [1.0, 2.0, 3.0, 4.0]
    })


def test_validate_valid_data(loader, sample_data):
    loader.validate_data(sample_data)


def test_validate_empty_data(loader):
    data = pd.DataFrame()

    with pytest.raises(DataLoadError):
        loader.validate_data(data)


def test_validate_duplicate_columns(loader):
    data = pd.DataFrame(
        [[1, 2]],
        columns=["Signal", "Signal"]
    )

    with pytest.raises(DataLoadError):
        loader.validate_data(data)


def test_load_nonexistent_file(loader):
    with pytest.raises(DataLoadError):
        loader.load_file("nonexistent_file.csv")


def test_get_summary(loader, sample_data):
    summary = loader.get_summary(sample_data)

    assert summary["rows"] == 4
    assert summary["columns"] == 2
    assert summary["column_names"] == ["Time", "Signal"]
    assert summary["duplicate_rows"] == 0