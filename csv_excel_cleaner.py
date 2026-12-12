import os
import glob
import pandas as pd


def merge_and_clean_csv_to_excel(input_folder: str, output_excel: str) -> None:
    """
    Merges multiple CSV files from a folder, cleans whitespace,
    removes duplicate rows, formats columns, and exports to a clean Excel file.
    """
    csv_files = glob.glob(os.path.join(input_folder, "*.csv"))
    if not csv_files:
        print(f"No CSV files found in '{input_folder}'.")
        return

    dataframes = []
    for file_path in csv_files:
        df = pd.read_csv(file_path)
        df["Source_File"] = os.path.basename(file_path)
        dataframes.append(df)

    combined_df = pd.concat(dataframes, ignore_index=True)

    # Strip extra leading/trailing whitespace from text columns
    for col in combined_df.select_dtypes(include=["object"]).columns:
        combined_df[col] = combined_df[col].astype(str).str.strip()

    # Drop completely empty rows and duplicate entries
    initial_rows = len(combined_df)
    combined_df.dropna(how="all", inplace=True)
    combined_df.drop_duplicates(inplace=True)
    cleaned_rows = len(combined_df)

    # Export to formatted Excel spreadsheet
    with pd.ExcelWriter(output_excel, engine="openpyxl") as writer:
        combined_df.to_excel(writer, index=False, sheet_name="Cleaned_Data")

    print(f"Processed {len(csv_files)} file(s).")
    print(f"Removed {initial_rows - cleaned_rows} duplicate/empty row(s).")
    print(f"Saved {cleaned_rows} clean rows to '{output_excel}'.")


if __name__ == "__main__":
    # Example usage
    os.makedirs("sample_data", exist_ok=True)
    merge_and_clean_csv_to_excel(
        input_folder="sample_data",
        output_excel="cleaned_report.xlsx"
    )
