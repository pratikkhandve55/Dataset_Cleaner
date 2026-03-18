#  Data Cleaning App

A Streamlit web application that allows users to upload, inspect, clean, and download CSV or Excel files.

## Features

- Upload CSV or Excel (.xlsx / .xls) files
- View missing value statistics per column
- Remove rows with missing values
- Fill missing values using: mean, median, mode, zero, or "Unknown"
- Detect and remove duplicate rows
- Download the cleaned file as CSV or Excel
- Reset to original data at any time
## deployed link 

link -  https://datasetcleaner-uiafrahhxuii3qzqckc9mm.streamlit.app/

### Upload section
![upload Page](screenshots/uploadpage.png)

### missing values 
 ![upload page](screenshots/missingval.png)
  
### download Cleaned File
  ![download cleaned file](screenshots/download.png)
## Project Structure

```
data_cleaning_app/
├── app.py                  # Main Streamlit app
├── requirements.txt
├── README.md
├── utils/
│   ├── __init__.py
│   ├── analyzer.py         # Missing value and duplicate analysis
│   ├── cleaner.py          # Cleaning functions
│   └── file_handler.py     # File read/write utilities
└── sample_data/
    └── sample.csv          # Dirty sample file for testing


  
