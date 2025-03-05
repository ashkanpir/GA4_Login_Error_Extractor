import os
import json
import logging
import pandas as pd
from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import RunReportRequest, DateRange, Metric, Dimension, Filter, FilterExpression

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# Load configuration
CONFIG_PATH = "config.json"
if not os.path.exists(CONFIG_PATH):
    raise FileNotFoundError(f"Missing configuration file: {CONFIG_PATH}")

with open(CONFIG_PATH, "r") as config_file:
    config = json.load(config_file)

GA4_PROPERTY_ID = config.get("GA4_PROPERTY_ID")
CREDENTIALS_PATH = config.get("GOOGLE_APPLICATION_CREDENTIALS")
OUTPUT_DIR = config.get("OUTPUT_DIR", "output")

# Set up authentication
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = CREDENTIALS_PATH

# Initialize GA4 client
client = BetaAnalyticsDataClient()


def fetch_login_errors():
    """Fetch login error events from GA4."""
    login_error_filter = FilterExpression(
        filter=Filter(field_name="eventName", string_filter=Filter.StringFilter(value="login_error"))
    )

    request = RunReportRequest(
        property=f"properties/{GA4_PROPERTY_ID}",
        date_ranges=[DateRange(start_date="120daysAgo", end_date="today")],
        dimensions=[
            Dimension(name="customEvent:brand"),
            Dimension(name="customEvent:error_code"),
            Dimension(name="customEvent:error_status"),
            Dimension(name="customEvent:error_message"),
        ],
        metrics=[Metric(name="eventCount")],
        dimension_filter=login_error_filter,
    )

    try:
        response = client.run_report(request)
        logging.info("GA4 login error data fetched successfully.")
        return response
    except Exception as e:
        logging.error(f"Failed to fetch login error data: {e}")
        return None


def process_response(response):
    """Process the API response into structured DataFrames."""
    error_data = {
        "error_code": [],
        "error_status": [],
        "error_message": []
    }

    if not response:
        return None

    for row in response.rows:
        brand = row.dimension_values[0].value
        error_code = row.dimension_values[1].value
        error_status = row.dimension_values[2].value
        error_message = row.dimension_values[3].value
        count = row.metric_values[0].value

        error_data["error_code"].append([brand, "login_error", error_code, count])
        error_data["error_status"].append([brand, "login_error", error_status, count])
        error_data["error_message"].append([brand, "login_error", error_message, count])

    logging.info("Processed GA4 login error data into DataFrames.")
    return {
        "error_code": pd.DataFrame(error_data["error_code"], columns=["Brand", "Category", "Error Code", "Count"]),
        "error_status": pd.DataFrame(error_data["error_status"],
                                     columns=["Brand", "Category", "Error Status", "Count"]),
        "error_message": pd.DataFrame(error_data["error_message"],
                                      columns=["Brand", "Category", "Error Message", "Count"]),
    }


def save_to_csv(dataframes):
    """Save processed DataFrames as CSV files."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    file_paths = {}

    for key, df in dataframes.items():
        file_path = os.path.join(OUTPUT_DIR, f"GA4_login_error_{key}.csv")
        df.to_csv(file_path, index=False, encoding="utf-8")
        file_paths[key] = file_path
        logging.info(f"Saved {key} data to {file_path}")

    return file_paths


def main():
    response = fetch_login_errors()
    dataframes = process_response(response)
    if dataframes:
        save_to_csv(dataframes)


if __name__ == "__main__":
    main()
