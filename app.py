from pathlib import Path

from src.data_loader import DataLoader, DataLoadError
from src.data_cleaner import DataCleaner, DataCleaningError
from src.statistics import (
    StatisticalAnalyzer,
    StatisticalAnalysisError
)


def main():

    print("=" * 60)
    print("                      LabSense")
    print("           Scientific Data Analysis System")
    print("=" * 60)

    loader = DataLoader()
    cleaner = DataCleaner()
    analyzer = StatisticalAnalyzer()

    file_path = input(
        "\nEnter your dataset path: "
    ).strip().strip('"')

    try:

        # STEP 1: Load dataset
        data = loader.load_file(file_path)

        print("\n[1] Dataset loaded successfully!")

        # STEP 2: Display original information
        summary = loader.get_summary(data)

        print("\n[2] Original Dataset Overview")
        print("-" * 40)

        print(f"Rows: {summary['rows']}")
        print(f"Columns: {summary['columns']}")

        print("\nMissing Values:")
        for column, count in summary["missing_values"].items():
            print(f"{column}: {count}")

        # STEP 3: Clean dataset
        cleaned_data, cleaning_report = cleaner.clean_data(
            data,
            missing_strategy="median",
            remove_duplicate_rows=True
        )

        print("\n[3] Data Cleaning Completed!")
        print("-" * 40)

        print(f"Rows before: {cleaning_report['rows_before']}")
        print(f"Rows after: {cleaning_report['rows_after']}")

        print(
            f"Duplicates removed: "
            f"{cleaning_report['duplicates_removed']}"
        )

        print(
            f"Missing values after: "
            f"{cleaning_report['missing_values_after']}"
        )

        # STEP 4: Outlier Detection
        print("\n[4] Outlier Detection")
        print("-" * 40)

        for column, details in cleaning_report["outliers"].items():

            print(
                f"{column}: {details['count']} outliers"
            )

        # STEP 5: Statistical Analysis
        print("\n[5] Statistical Analysis")
        print("-" * 40)

        analysis = analyzer.analyze(cleaned_data)

        descriptive_stats = analysis[
            "descriptive_statistics"
        ]

        print("\nDescriptive Statistics:")
        print(descriptive_stats.round(3).to_string())

        # STEP 6: Correlation Analysis
        correlation = analysis["correlation_matrix"]

        if not correlation.empty:

            print("\nCorrelation Matrix:")
            print(correlation.round(3).to_string())

        print("\nStrong Correlations:")
        strong_correlations = analysis["strong_correlations"]

        if strong_correlations:

            for item in strong_correlations:

                print(
                    f"{item['variable_1']} <-> "
                    f"{item['variable_2']}: "
                    f"{item['correlation']:.3f}"
                )

        else:
            print("No strong correlations detected.")

        # STEP 7: Save outputs
        output_directory = Path("data/processed")

        output_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        cleaned_data.to_csv(
            output_directory / "cleaned_data.csv",
            index=False
        )

        descriptive_stats.to_csv(
            output_directory / "statistical_summary.csv"
        )

        if not correlation.empty:

            correlation.to_csv(
                output_directory / "correlation_matrix.csv"
            )

        print("\n[6] Analysis completed successfully!")

        print("\nGenerated Files:")
        print("- cleaned_data.csv")
        print("- statistical_summary.csv")

        if not correlation.empty:
            print("- correlation_matrix.csv")

        print("\nThank you for using LabSense!")

    except (
        DataLoadError,
        DataCleaningError,
        StatisticalAnalysisError
    ) as error:

        print(f"\nLabSense Error: {error}")

    except Exception as error:

        print(f"\nUnexpected Error: {error}")

if __name__ == "__main__":
    main()