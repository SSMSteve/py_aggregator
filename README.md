# py_aggregator

A Python project for aggregating and processing data.

## JSON File Combiner

This project includes functionality to combine PDF search results data with DICOM data to create a unified prompt data structure.

### Files

- `combine_json_files.py` - Main script with the `combine_json_files()` function
- `example_usage.py` - Example usage demonstrations
- `data/` - Input JSON files directory
- `output/` - Default output directory for combined files

### Usage

#### Basic Usage

```python
from combine_json_files import combine_json_files

# Combine files using default paths
result = combine_json_files(
    "data/24-12-00016_PatientID_Search_results_data_PDF.json",
    "data/24-12-00016MDAC_Arevalo_Martinez v Palmer_Tsuruda_dicom.json"
)
print(f"Combined file created at: {result}")
```

#### Custom Output Directory

```python
# Specify custom output directory
result = combine_json_files(
    "data/24-12-00016_PatientID_Search_results_data_PDF.json",
    "data/24-12-00016MDAC_Arevalo_Martinez v Palmer_Tsuruda_dicom.json",
    "my_custom_output"
)
```

#### Command Line Usage

```bash
# Run the main script with default settings
python combine_json_files.py

# Run the example usage script
python example_usage.py
```

### Function Parameters

- `pdf_search_file_path` (str): Path to the PDF search results JSON file
- `dicom_file_path` (str): Path to the DICOM JSON file
- `output_dir` (str, optional): Directory to save the output file (default: "output")

### Output Structure

The combined JSON file contains:
- `caseInfo`: Basic case information and metadata
- `pdfSearchResults`: All PDF search results data with document count
- `dicomData`: DICOM data including images, institutions, and accession numbers
- `summary`: Statistical summary of the combined data

### Example Output

```json
{
  "caseInfo": {
    "mlcNumber": "24-12-00016",
    "mlcRoot": "24-12-00016MDAC_Arevalo_Martinez v Palmer_Tsuruda",
    "createdDate": "2025-08-01T12:44:55.742970",
    "description": "Combined prompt data structure for case 24-12-00016"
  },
  "pdfSearchResults": {
    "totalDocuments": 4,
    "documents": [...]
  },
  "dicomData": {
    "totalDicoms": 1,
    "dicoms": [...],
    "institutions": [...],
    "accessionNumbers": [...]
  },
  "summary": {
    "totalPdfPages": 21,
    "totalDicomImages": 1,
    "institutionsCount": 7,
    "accessionNumbersCount": 7
  }
}
```