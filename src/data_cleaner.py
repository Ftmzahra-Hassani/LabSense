import pandas as pd


class DataCleaningError(Exception):
    """Custom exception for data cleaning errors."""
    pass


class DataCleaner:
    """
    Handles data cleaning and preprocessing operations.
    """

    def detect_missing_values(self, data):
        """Detect missing values in each column."""

        return data.isnull().sum()

    def detect_duplicates(self, data):
        """Count duplicated rows."""

        return int(data.duplicated().sum())

    def remove_duplicates(self, data):
        """Remove duplicated rows without modifying the original."""

        return data.drop_duplicates().copy()

    def handle_missing_values(self, data, strategy="median"):
        """
        Handle missing values using different strategies.

        Available strategies:
        - mean
        - median
        - mode
        - drop_rows
        """

        if strategy not in {"mean", "median", "mode", "drop_rows"}:
            raise DataCleaningError(
                f"Unsupported missing value strategy: {strategy}"
            )

        cleaned_data = data.copy()

        if strategy == "drop_rows":
            return cleaned_data.dropna().copy()

        for column in cleaned_data.columns:

            if cleaned_data[column].isnull().sum() == 0:
                continue

            if strategy == "mean":

                if pd.api.types.is_numeric_dtype(cleaned_data[column]):
                    fill_value = cleaned_data[column].mean()
                else:
                    fill_value = cleaned_data[column].mode()

            elif strategy == "median":

                if pd.api.types.is_numeric_dtype(cleaned_data[column]):
                    fill_value = cleaned_data[column].median()
                else:
                    fill_value = cleaned_data[column].mode()

            else:
                fill_value = cleaned_data[column].mode()

            if hasattr(fill_value, "empty"):

                if not fill_value.empty:
                    cleaned_data[column] = cleaned_data[column].fillna(
                        fill_value.iloc[0]
                    )

            elif pd.notna(fill_value):
                cleaned_data[column] = cleaned_data[column].fillna(
                    fill_value
                )

        return cleaned_data

    def detect_outliers(self, data):
        """
        Detect numerical outliers using the IQR method.

        Returns the number of outliers in each numerical column.
        """

        outlier_report = {}

        numeric_data = data.select_dtypes(include="number")

        for column in numeric_data.columns:

            q1 = numeric_data[column].quantile(0.25)
            q3 = numeric_data[column].quantile(0.75)

            iqr = q3 - q1

            lower_bound = q1 - 1.5 * iqr
            upper_bound = q3 + 1.5 * iqr

            outliers = (
                (numeric_data[column] < lower_bound) |
                (numeric_data[column] > upper_bound)
            )

            outlier_report[column] = {
                "count": int(outliers.sum()),
                "lower_bound": float(lower_bound),
                "upper_bound": float(upper_bound)
            }

        return outlier_report

    def clean_data(
        self,
        data,
        missing_strategy="median",
        remove_duplicate_rows=True
    ):
        """
        Perform the complete data cleaning process.
        """

        if data.empty:
            raise DataCleaningError(
                "Cannot clean an empty dataset."
            )

        cleaned_data = data.copy()

        # Initial statistics
        rows_before = len(cleaned_data)

        missing_before = int(
            cleaned_data.isnull().sum().sum()
        )

        duplicates_before = self.detect_duplicates(
            cleaned_data
        )

        # Step 1: Remove duplicated rows
        if remove_duplicate_rows:
            cleaned_data = self.remove_duplicates(
                cleaned_data
            )
# Step 2: Handle missing values
        cleaned_data = self.handle_missing_values(
            cleaned_data,
            strategy=missing_strategy
        )

        # Step 3: Detect outliers
        outliers = self.detect_outliers(cleaned_data)

        # Final statistics
        rows_after = len(cleaned_data)

        missing_after = int(
            cleaned_data.isnull().sum().sum()
        )

        report = {
            "rows_before": rows_before,
            "rows_after": rows_after,
            "duplicates_removed": (
                duplicates_before if remove_duplicate_rows else 0
            ),
            "missing_values_before": missing_before,
            "missing_values_after": missing_after,
            "outliers": outliers
        }

        return cleaned_data, report