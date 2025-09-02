import pandas as pd
import os
import sys

# ==============================================================================
# CONFIGURATION SECTION: Defines the mapping logic and output format.
# ==============================================================================

# 1. Hardcoded target two-row header structure.
pemd_headers = [
    ('PEMD.FIPI.FORIND.BUY.M', 'FIPI, FOREIGN INDIVIDUAL, GROSS BUY'), ('PEMD.FIPI.FORCOR.BUY.M', 'FIPI, FOREIGN CORPORATES , GROSS BUY'), ('PEMD.FIPI.OVERPAK.BUY.M', 'FIPI, OVERSEAS PAKISTANI, GROSS BUY'), ('PEMD.FIPI.BUY.M', 'FIPI, NET, GROSS BUY'), ('PEMD.FIPI.FORIND.SELL.M', 'FIPI, FOREIGN INDIVIDUAL, GROSS SELL'), ('PEMD.FIPI.FORCOR.SELL.M', 'FIPI, FOREIGN CORPORATES , GROSS SELL'), ('PEMD.FIPI.OVERPAK.SELL.M', 'FIPI, OVERSEAS PAKISTANI, GROSS SELL'), ('PEMD.FIPI.SELL.M', 'FIPI, NET, GROSS SELL'), ('PEMD.FIPI.FORIND.NETPKR.M', 'FIPI, FOREIGN INDIVIDUAL, NET BUY / (SELL) PKR'), ('PEMD.FIPI.FORCOR.NETPKR.M', 'FIPI, FOREIGN CORPORATES , NET BUY / (SELL) PKR'), ('PEMD.FIPI.OVERPAK.NETPKR.M', 'FIPI, OVERSEAS PAKISTANI, NET BUY / (SELL) PKR'), ('PEMD.FIPI.NETPKR.M', 'FIPI, NET BUY / (SELL) PKR'), ('PEMD.FIPI.FORIND.NETUSD.M', 'FIPI, FOREIGN INDIVIDUAL, NET BUY / (SELL) USD'), ('PEMD.FIPI.FORCOR.NETUSD.M', 'FIPI, FOREIGN CORPORATES , NET BUY / (SELL) USD'), ('PEMD.FIPI.OVERPAK.NETUSD.M', 'FIPI, OVERSEAS PAKISTANI, NET BUY / (SELL) USD'), ('PEMD.FIPI.NETUSD.M', 'FIPI, NET BUY / (SELL) USD'),
    ('PEMD.LIPI.IND.BUY.M', 'LIPI, INDIVIDUALS, GROSS BUY'), ('PEMD.LIPI.COM.BUY.M', 'LIPI, COMPANIES, GROSS BUY'), ('PEMD.LIPI.BANK.BUY.M', 'LIPI, BANKS / DFI, GROSS BUY'), ('PEMD.LIPI.NBFC.BUY.M', 'LIPI, NBFC, GROSS BUY'), ('PEMD.LIPI.MUTFUND.BUY.M', 'LIPI, MUTUAL FUNDS, GROSS BUY'), ('PEMD.LIPI.OTHERORG.BUY.M', 'LIPI, OTHER ORGANIZATION, GROSS BUY'), ('PEMD.LIPI.BROTRADE.BUY.M', 'LIPI, BROKER PROPRIETARY TRADING, GROSS BUY'), ('PEMD.LIPI.INSCOM.BUY.M', 'LIPI, INSURANCE COMPANIES, GROSS BUY'), ('PEMD.LIPI.NET.BUY.M', 'LIPI, NET, GROSS BUY'), ('PEMD.LIPI.IND.SELL.M', 'LIPI, INDIVIDUALS, GROSS SELL'), ('PEMD.LIPI.COM.SELL.M', 'LIPI, COMPANIES, GROSS SELL'), ('PEMD.LIPI.BANK.SELL.M', 'LIPI, BANKS / DFI, GROSS SELL'), ('PEMD.LIPI.NBFC.SELL.M', 'LIPI, NBFC, GROSS SELL'), ('PEMD.LIPI.MUTFUND.SELL.M', 'LIPI, MUTUAL FUNDS, GROSS SELL'), ('PEMD.LIPI.OTHERORG.SELL.M', 'LIPI, OTHER ORGANIZATION, GROSS SELL'), ('PEMD.LIPI.BROTRADE.SELL.M', 'LIPI, BROKER PROPRIETARY TRADING, GROSS SELL'), ('PEMD.LIPI.INSCOM.SELL.M', 'LIPI, INSURANCE COMPANIES, GROSS SELL'), ('PEMD.LIPI.NET.SELL.M', 'LIPI, NET, GROSS SELL'), ('PEMD.LIPI.IND.NETPKR.M', 'LIPI, INDIVIDUALS, NET BUY / (SELL) PKR'), ('PEMD.LIPI.COM.NETPKR.M', 'LIPI, COMPANIES, NET BUY / (SELL) PKR'), ('PEMD.LIPI.BANK.NETPKR.M', 'LIPI, BANKS / DFI, NET BUY / (SELL) PKR'), ('PEMD.LIPI.NBFC.NETPKR.M', 'LIPI, NBFC, NET BUY / (SELL) PKR'), ('PEMD.LIPI.MUTFUND.NETPKR.M', 'LIPI, MUTUAL FUNDS, NET BUY / (SELL) PKR'), ('PEMD.LIPI.OTHERORG.NETPKR.M', 'LIPI, OTHER ORGANIZATION, NET BUY / (SELL) PKR'), ('PEMD.LIPI.BROTRADE.NETPKR.M', 'LIPI, BROKER PROPRIETARY TRADING, NET BUY / (SELL) PKR'), ('PEMD.LIPI.INSCOM.NETPKR.M', 'LIPI, INSURANCE COMPANIES, NET BUY / (SELL) PKR'), ('PEMD.LIPI.NET.NETPKR.M', 'LIPI, NET BUY / (SELL) PKR'), ('PEMD.LIPI.IND.NETUSD.M', 'LIPI, INDIVIDUALS, NET BUY / (SELL) USD'), ('PEMD.LIPI.COM.NETUSD.M', 'LIPI, COMPANIES, NET BUY / (SELL) USD'), ('PEMD.LIPI.BANK.NETUSD.M', 'LIPI, BANKS / DFI, NET BUY / (SELL) USD'), ('PEMD.LIPI.NBFC.NETUSD.M', 'LIPI, NBFC, NET BUY / (SELL) USD'), ('PEMD.LIPI.MUTFUND.NETUSD.M', 'LIPI, MUTUAL FUNDS, NET BUY / (SELL) USD'), ('PEMD.LIPI.OTHERORG.NETUSD.M', 'LIPI, OTHER ORGANIZATION, NET BUY / (SELL) USD'), ('PEMD.LIPI.BROTRADE.NETUSD.M', 'LIPI, BROKER PROPRIETARY TRADING, NET BUY / (SELL) USD'), ('PEMD.LIPI.INSCOM.NETUSD.M', 'LIPI, INSURANCE COMPANIES, NET BUY / (SELL) USD'), ('PEMD.LIPI.NET.NETUSD.M', 'LIPI, NET BUY / (SELL) USD')
]
pemd_ids = [h[0] for h in pemd_headers]

# 2. Mapping dictionaries for universal translation.
client_type_map = {
    'FOREIGN CORPORATES': 'FORCOR', 'FOREIGN INDIVIDUAL': 'FORIND',
    'OVERSEAS PAKISTANI': 'OVERPAK', 'BANKS / DFI': 'BANK',
    'BROKER PROPRIETARY TRADING': 'BROTRADE', 'COMPANIES': 'COM',
    'INDIVIDUALS': 'IND', 'INSURANCE COMPANIES': 'INSCOM',
    'MUTUAL FUNDS': 'MUTFUND', 'NBFC': 'NBFC',
    'OTHER ORGANIZATION': 'OTHERORG'
}

metric_map = {
    'GROSS BUY - PKR': 'BUY', 'GROSS SELL - PKR': 'SELL',
    'NET BUY / (SELL) - PKR': 'NETPKR', 'NET BUY / (SELL) - USD': 'NETUSD'
}

# ==============================================================================
# CORE LOGIC SECTION
# ==============================================================================

def find_source_files(root_directory):
    """Scans a directory and its subfolders for fipi*.csv and lipi*.csv files."""
    found_files = []
    for dirpath, _, filenames in os.walk(root_directory):
        for filename in filenames:
            fname_lower = filename.lower()
            if (fname_lower.startswith('fipi') or fname_lower.startswith('lipi')) and fname_lower.endswith('.csv'):
                full_path = os.path.join(dirpath, filename)
                found_files.append(full_path)
    return found_files

def clean_numeric(value_str):
    """Cleans and converts a string value to a numeric type."""
    if pd.isna(value_str): return 0
    s = str(value_str).strip().replace(',', '')
    if not s: return 0
    if s.startswith('(') and s.endswith(')'):
        s = '-' + s[1:-1]
    return pd.to_numeric(s, errors='coerce')

def process_source_file(file_path, portfolio_type, mapped_data):
    """Reads and processes every relevant row from a source file."""
    try:
        df = pd.read_csv(file_path, header=0, skipinitialspace=True)
    except Exception as e:
        print(f"ERROR: Could not read file {file_path}. Reason: {e}")
        return

    df.columns = [str(col).strip() for col in df.columns]
    
    # Use a flag to ensure we only process the FIRST total row we find, which is the equity total.
    has_processed_equity_total = False

    # Iterate over every row without filtering first.
    for _, row in df.iterrows():
        segment = str(row.get('SEGMENT', '')).strip().upper()
        client_type_raw = str(row.get('CLIENT TYPE', '')).strip().upper()
        
        client_code = None
        
        # Case 1: Standard EQUITY client row
        if segment == 'EQUITY':
            client_code = client_type_map.get(client_type_raw)
        
        # Case 2: EQUITY Total row
        elif segment == 'TOTAL' and not has_processed_equity_total:
            if portfolio_type == 'FIPI':
                client_code = ''  # Creates PEMD.FIPI.BUY.M
            else:  # LIPI
                client_code = 'NET' # Creates PEMD.LIPI.NET.BUY.M
            has_processed_equity_total = True # Set flag so we ignore subsequent totals (e.g., Debt)

        # If we didn't identify this row as one we care about, skip to the next one.
        if client_code is None:
            continue

        # If we have a valid client_code, map all its metrics.
        for metric_col_name, metric_code in metric_map.items():
            if metric_col_name in row:
                pemd_key_parts = ['PEMD', portfolio_type, client_code, f'{metric_code}.M']
                pemd_key = '.'.join(filter(None, pemd_key_parts))
                value = clean_numeric(row[metric_col_name])
                mapped_data[pemd_key] = mapped_data.get(pemd_key, 0) + value

def main():
    """Main function to find, process, and consolidate data files."""
    print("--- Automated Data Mapping Script (v3 - Final) ---")
    
    script_directory = os.path.dirname(os.path.abspath(__file__))
    print(f"Scanning the script's directory and all subdirectories:\n{script_directory}\n")

    source_files = find_source_files(script_directory)

    if not source_files:
        print("No source files (fipi*.csv, lipi*.csv) found. Exiting.")
        return
        
    print(f"Found {len(source_files)} source file(s):")
    for f in source_files:
        print(f"  - {os.path.basename(f)}")
    print("\nStarting processing...")

    final_mapped_data = {}
    for path in source_files:
        filename = os.path.basename(path).lower()
        portfolio_type = 'FIPI' if 'fipi' in filename else 'LIPI'
        print(f"Processing: {os.path.basename(path)} as {portfolio_type}")
        process_source_file(path, portfolio_type, final_mapped_data)
        
    if not final_mapped_data:
        print("No valid data was processed. Exiting.")
        return

    result_df = pd.DataFrame([final_mapped_data])
    result_df = result_df.reindex(columns=pemd_ids).fillna(0)
    result_df.index = ['2025-08']
    result_df.columns = pd.MultiIndex.from_tuples(pemd_headers)

    output_filename = 'PEMD_DATA_FINAL_OUTPUT.csv'
    output_path = os.path.join(script_directory, output_filename)

    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        f.write(',' + ','.join(result_df.columns.get_level_values(0)) + '\n')
        f.write(',' + ','.join(f'"{c}"' for c in result_df.columns.get_level_values(1)) + '\n')
    result_df.to_csv(output_path, mode='a', header=False, encoding='utf-8')

    print("\n-------------------------------------------------")
    print(f"Processing complete.")
    print(f"Aggregated results saved to: {output_path}")
    print("-------------------------------------------------")

if __name__ == "__main__":
    main()