import logging
from pyspark.sql.functions import col

# Set up a logger specifically for our testing module
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("DataQualityTest")

def test_data_contract(df, expected_columns):
    test_results = {"Passed": 0, "Failed": 0, "Errors": []}

    # Schema Validation (Automated Schema Testing)
    actual_columns = set(df.columns)
    missing_cols = set(expected_columns) - actual_columns
    if missing_cols:
        test_results["Failed"] += 1
        test_results["Errors"].append(f"Schema Mismatch: Missing columns {missing_cols}")
    else:
        test_results["Passed"] += 1

    # Null Value Check (Product_ID must exist)
    null_ids = df.filter(col("Product_ID").isNull()).count()
    if null_ids > 0:
        test_results["Failed"] += 1
        test_results["Errors"].append(f"Data Violation: Found {null_ids} null Product_IDs.")
    else:
        test_results["Passed"] += 1

    # Range Check (Price must be positive)
    invalid_prices = df.filter(col("Unit_Price") < 0).count()
    if invalid_prices > 0:
        test_results["Failed"] += 1
        test_results["Errors"].append(f"Data Violation: Found {invalid_prices} negative Unit_Prices.")
    else:
        test_results["Passed"] += 1

    # Output the formal test report
    logger.info(f"Data Quality Report: {test_results['Passed']} Passed, {test_results['Failed']} Failed.")
    if test_results["Failed"] > 0:
        logger.error(f"PIPELINE HALTED due to QA Failures: {test_results['Errors']}")
        raise ValueError(f"Automated Data Quality Checks Failed: {test_results['Errors']}")

    return True
