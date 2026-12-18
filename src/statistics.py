import pandas as pd


class StatisticalAnalysisError(Exception):
    """Custom exception for statistical analysis errors."""
    pass


class StatisticalAnalyzer:
    """
    Performs statistical analysis on numerical datasets.
    """

    def get_numeric_data(self, data):
        """Extract numerical columns from the dataset."""

        if data.empty:
            raise StatisticalAnalysisError(
                "Cannot analyze an empty dataset."
            )

        numeric_data = data.select_dtypes(include="number")

        if numeric_data.empty:
            raise StatisticalAnalysisError(
                "The dataset contains no numerical columns."
            )

        return numeric_data

    def calculate_descriptive_statistics(self, data):
        """
        Calculate descriptive statistics for numerical columns.
        """

        numeric_data = self.get_numeric_data(data)

        statistics = {}

        for column in numeric_data.columns:

            values = numeric_data[column].dropna()

            if values.empty:
                continue

            statistics[column] = {
                "count": int(values.count()),
                "mean": float(values.mean()),
                "median": float(values.median()),
                "std": float(values.std()),
                "variance": float(values.var()),
                "minimum": float(values.min()),
                "maximum": float(values.max()),
                "range": float(values.max() - values.min()),
                "q1": float(values.quantile(0.25)),
                "q3": float(values.quantile(0.75)),
                "skewness": float(values.skew()),
                "kurtosis": float(values.kurt())
            }

        return pd.DataFrame(statistics).T

    def calculate_correlation(self, data, method="pearson"):
        """
        Calculate correlation between numerical variables.

        Supported methods:
        - pearson
        - spearman
        - kendall
        """

        numeric_data = self.get_numeric_data(data)

        if method not in {"pearson", "spearman", "kendall"}:
            raise StatisticalAnalysisError(
                f"Unsupported correlation method: {method}"
            )

        if len(numeric_data.columns) < 2:
            raise StatisticalAnalysisError(
                "At least two numerical columns are required "
                "for correlation analysis."
            )

        return numeric_data.corr(method=method)

    def get_strong_correlations(
        self,
        correlation_matrix,
        threshold=0.7
    ):
        """
        Find strongly correlated pairs of variables.
        """

        if not 0 <= threshold <= 1:
            raise StatisticalAnalysisError(
                "Threshold must be between 0 and 1."
            )

        strong_correlations = []

        columns = correlation_matrix.columns

        for i in range(len(columns)):

            for j in range(i + 1, len(columns)):

                correlation = correlation_matrix.iloc[i, j]

                if pd.notna(correlation) and abs(correlation) >= threshold:

                    strong_correlations.append({
                        "variable_1": columns[i],
                        "variable_2": columns[j],
                        "correlation": float(correlation)
                    })

        return strong_correlations

    def analyze(self, data):
        """
        Perform complete statistical analysis.
        """

        statistics = self.calculate_descriptive_statistics(data)

        numeric_data = self.get_numeric_data(data)

        if len(numeric_data.columns) >= 2:

            correlation = self.calculate_correlation(data)

            strong_correlations = self.get_strong_correlations(
                correlation
            )

        else:

            correlation = pd.DataFrame()
            strong_correlations = []

        return {
            "descriptive_statistics": statistics,
            "correlation_matrix": correlation,
            "strong_correlations": strong_correlations
        }