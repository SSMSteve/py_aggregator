#!/usr/bin/env python3
"""
Example usage of the combine_json_files function with custom file paths.
"""

from combine_json_files import combine_json_files


def main():
    """
    Example demonstrating how to use the combine_json_files function with custom paths.
    """
    
    # Example 1: Using the default files
    print("Example 1: Using default file paths")
    try:
        pdf_file = "data/24-12-00016_PatientID_Search_results_data_PDF.json"
        dicom_file = "data/24-12-00016MDAC_Arevalo_Martinez v Palmer_Tsuruda_dicom.json"
        
        output_path = combine_json_files(pdf_file, dicom_file)
        print(f"✓ Successfully created: {output_path}")
        
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print("\n" + "="*60 + "\n")
    
    # Example 2: Using custom file paths and output directory
    print("Example 2: Using custom file paths and output directory")
    try:
        # You can modify these paths as needed
        custom_pdf_file = "data/24-12-00016_PatientID_Search_results_data_PDF.json"
        custom_dicom_file = "data/24-12-00016MDAC_Arevalo_Martinez v Palmer_Tsuruda_dicom.json"
        custom_output_dir = "custom_output"
        
        output_path = combine_json_files(
            pdf_search_file_path=custom_pdf_file,
            dicom_file_path=custom_dicom_file,
            output_dir=custom_output_dir
        )
        print(f"✓ Successfully created: {output_path}")
        
    except Exception as e:
        print(f"✗ Error: {e}")
    
    print("\n" + "="*60 + "\n")
    
    # Example 3: Function usage in a script
    print("Example 3: Function signature and parameters")
    print("""
    Function: combine_json_files(pdf_search_file_path, dicom_file_path, output_dir="output")
    
    Parameters:
    - pdf_search_file_path (str): Path to the PDF search results JSON file
    - dicom_file_path (str): Path to the DICOM JSON file  
    - output_dir (str): Directory to save the output file (default: "output")
    
    Returns:
    - str: Path to the created output file
    
    Example usage:
    
    from combine_json_files import combine_json_files
    
    # Basic usage
    result = combine_json_files(
        "path/to/pdf_file.json",
        "path/to/dicom_file.json"
    )
    
    # With custom output directory
    result = combine_json_files(
        "path/to/pdf_file.json", 
        "path/to/dicom_file.json",
        "my_output_folder"
    )
    """)


if __name__ == "__main__":
    main()
