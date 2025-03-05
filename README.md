# GA4 Login Error Extractor

## Overview
The **GA4 Login Error Extractor** is a Python script designed to fetch, process, and save login error events from **Google Analytics 4 (GA4)**. It helps analyze failed login attempts across different brands by extracting error codes, error statuses, and error messages.

## Features
- Fetches **login error events** from GA4 using the Google Analytics Data API.
- Processes API responses into structured **Pandas DataFrames**.
- Saves results as **CSV files** for further analysis.
- Uses a **config.json** file for easy configuration.
- Implements **logging** for debugging and monitoring.

## Installation
### 1️⃣ Clone the Repository
```bash
git clone https://github.com/AshNeatPlay/GA4_Login_Error_Extractor.git
cd GA4_Login_Error_Extractor
```

### 2️⃣ Set Up a Virtual Environment (Optional but Recommended)
```bash
python -m venv .venv
source .venv/bin/activate  # On macOS/Linux
# .venv\Scripts\activate  # On Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

## Configuration
Create a `config.json` file in the project root:
```json
{
    "GA4_PROPERTY_ID": "YOUR_GA4_PROPERTY_ID",
    "GOOGLE_APPLICATION_CREDENTIALS": "/path/to/your/service-account.json",
    "OUTPUT_DIR": "output"
}
```

**⚠️ Important:** Keep `config.json` out of version control by adding it to `.gitignore`.

## Usage
Run the script using:
```bash
python ga4_login_errors.py
```

This will:
1. Authenticate using the **Google service account**.
2. Fetch **login error events** from GA4.
3. Process the response into structured DataFrames.
4. Save the results as CSV files in the `output/` directory.

## Output Files
The script generates:
- `GA4_login_error_error_code.csv` → Breakdown of login errors by **error code**.
- `GA4_login_error_error_status.csv` → Breakdown of login errors by **error status**.
- `GA4_login_error_error_message.csv` → Breakdown of login errors by **error message**.

## Troubleshooting
- **Authentication Issues** → Ensure the service account JSON file is correctly set in `config.json`.
- **No Data Retrieved** → Check if the GA4 property ID is correct and contains `login_error` events.
- **Permission Errors** → Ensure you have write access to the `output/` directory.

## License
This project is private and not open-source.

---
🚀 **Developed by AshNeatPlay**

