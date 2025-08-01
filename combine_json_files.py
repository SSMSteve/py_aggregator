#!/usr/bin/env python3
"""
Script to combine PDF search results data with DICOM data to create a prompt data structure.
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List


def combine_json_files(pdf_search_file_path: str, dicom_file_path: str, output_dir: str = "output") -> str:
    """
    Combine PDF search results data with DICOM data to create a unified prompt data structure.
    
    Args:
        pdf_search_file_path (str): Path to the PDF search results JSON file
        dicom_file_path (str): Path to the DICOM JSON file
        output_dir (str): Directory to save the output file (default: "output")
    
    Returns:
        str: Path to the created output file
    
    Raises:
        FileNotFoundError: If input files don't exist
        json.JSONDecodeError: If input files contain invalid JSON
        Exception: For other errors during processing
    """
    
    try:
        # Validate input files exist
        if not os.path.exists(pdf_search_file_path):
            raise FileNotFoundError(f"PDF search file not found: {pdf_search_file_path}")
        
        if not os.path.exists(dicom_file_path):
            raise FileNotFoundError(f"DICOM file not found: {dicom_file_path}")
        
        # Load PDF search results data
        print(f"Loading PDF search results from: {pdf_search_file_path}")
        with open(pdf_search_file_path, 'r', encoding='utf-8') as f:
            pdf_data = json.load(f)
        
        # Load DICOM data
        print(f"Loading DICOM data from: {dicom_file_path}")
        with open(dicom_file_path, 'r', encoding='utf-8') as f:
            dicom_data = json.load(f)
        
        # Create output directory if it doesn't exist
        Path(output_dir).mkdir(exist_ok=True)
        
        # Create combined data structure
        combined_data = create_prompt_data_structure(pdf_data, dicom_data)
        
        # Generate output filename
        output_filename = "24-12-00016_prompt_data_structure.json"
        output_path = os.path.join(output_dir, output_filename)
        
        # Save combined data
        print(f"Saving combined data to: {output_path}")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(combined_data, f, indent=2, ensure_ascii=False)
        
        print(f"Successfully created combined file: {output_path}")
        return output_path
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        raise
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON file: {e}")
        raise
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise


def create_prompt_data_structure(pdf_data: List[Dict[Any, Any]], dicom_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Create a unified prompt data structure from PDF and DICOM data.
    
    Args:
        pdf_data (List[Dict]): PDF search results data
        dicom_data (Dict): DICOM data
    
    Returns:
        Dict: Combined prompt data structure
    """
    
    # Extract common case information
    mlc_number = dicom_data.get("mlcNumber", "")
    mlc_root = dicom_data.get("mlcRoot", "")
    
    # Create the combined structure
    prompt_data = {
        "caseInfo": {
            "mlcNumber": mlc_number,
            "mlcRoot": mlc_root,
            "createdDate": datetime.now().isoformat(),
            "description": f"Combined prompt data structure for case {mlc_number}"
        },
        "pdfSearchResults": {
            "totalDocuments": len(pdf_data),
            "documents": pdf_data
        },
        "dicomData": {
            "importDate": dicom_data.get("importDate", ""),
            "modifiedDate": dicom_data.get("modifiedDate", ""),
            "totalDicoms": len(dicom_data.get("dicoms", [])),
            "dicoms": dicom_data.get("dicoms", []),
            "institutions": dicom_data.get("institutions", []),
            "accessionNumbers": dicom_data.get("accessionNumbers", []),
            "metadata": dicom_data.get("metadata", "")
        },
        "summary": {
            "totalPdfPages": sum(len(doc.get("pages", [])) for doc in pdf_data),
            "totalDicomImages": len(dicom_data.get("dicoms", [])),
            "institutionsCount": len(dicom_data.get("institutions", [])),
            "accessionNumbersCount": len(dicom_data.get("accessionNumbers", []))
        }
    }
    
    return prompt_data


def main():
    """
    Main function to demonstrate usage of the combine_json_files function.
    """
    # Default file paths (can be modified as needed)
    pdf_file = "data/24-12-00016_PatientID_Search_results_data_PDF.json"
    dicom_file = "data/24-12-00016MDAC_Arevalo_Martinez v Palmer_Tsuruda_dicom.json"
    
    try:
        output_path = combine_json_files(pdf_file, dicom_file)
        print(f"\nCombination completed successfully!")
        print(f"Output file created at: {output_path}")
        
    except Exception as e:
        print(f"Failed to combine files: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
