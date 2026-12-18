from pathlib import Path
import pandas as pd


class DataLoadError(Exception):
    """Custom exception for data loading errors."""
    pass


class DataLoader:

    SUPPORTED_FORMATS = {".csv", ".xlsx", ".xls"}

    def load_file(self, file_path):
        """
        Load a CSV or Excel file and validate its structure.
        """

        path = Path(file_path)

        # 1. Check whether the file exists
        if not path.exists():
            raise DataLoadError(f"File not found: {path}")

        # 2. Check the file extension
        if path.suffix.lower() not in self.SUPPORTED_FORMATS:
            raise DataLoadError(
                f"Unsupported file format: {path.suffix}"
            )

        try:
            # 3. Read the file
            if path.suffix.lower() == ".csv":
                data = pd.read_csv(path, encoding="utf-8-sig")

            else:
                data = pd.read_excel(path)

        except pd.errors.EmptyDataError:
            raise DataLoadError("The file is empty.")

        except UnicodeDecodeError:
            raise DataLoadError(
                "Unable to decode the CSV file. "
                "Please save it using UTF-8 encoding."
            )

        except Exception as error:
            raise DataLoadError(
                f"An error occurred while reading the file: {error}"
            )

        # 4. Validate the loaded dataset
        self.validate_data(data)

        return data

    def validate_data(self, data):
        """
        Check the basic structure of the dataset.
        """

        # Check whether the dataset has columns
        if len(data.columns) == 0:
            raise DataLoadError("The dataset has no columns.")

        # Check whether the dataset has rows
        if data.empty:
            raise DataLoadError("The dataset contains no records.")

        # Remove extra spaces from column names
        data.columns = [str(column).strip() for column in data.columns]

        # Check for empty column names
        if any(column == "" for column in data.columns):
            raise DataLoadError(
                "The dataset contains empty column names."
            )

        # Check for duplicate column names
        if data.columns.duplicated().any():
            raise DataLoadError(
                "The dataset contains duplicate column names."
            )

    def get_summary(self, data):
        """
        Return basic information about the dataset.
        """

        return {
            "rows": data.shape[0],
            "columns": data.shape[1],
            "column_names": list(data.columns),
            "data_types": data.dtypes.astype(str).to_dict(),
            "missing_values": data.isnull().sum().to_dict(),
            "duplicate_rows": int(data.duplicated().sum())
        }