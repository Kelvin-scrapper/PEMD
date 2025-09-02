import subprocess
import sys
import os
from datetime import date
import calendar

def get_previous_month_info():
    """Calculate the previous month's year, month, and formatted string."""
    today = date.today()
    
    # Determine the year and month of the previous month
    if today.month == 1:
        prev_month_year = today.year - 1
        prev_month = 12
    else:
        prev_month_year = today.year
        prev_month = today.month - 1
    
    # Create YYYY-MM format for the previous month
    prev_month_str = f"{prev_month_year}-{prev_month:02d}"
    
    return prev_month_year, prev_month, prev_month_str

def run_data_scraper():
    """Execute the main.py script to download FIPI and LIPI data."""
    print("=== STEP 1: Running Data Scraper ===")
    print("Executing main.py to download FIPI and LIPI data...")
    
    try:
        # Run main.py in the same directory
        result = subprocess.run([sys.executable, "main.py"], 
                              capture_output=True, 
                              text=True, 
                              cwd=os.path.dirname(os.path.abspath(__file__)))
        
        print("STDOUT:", result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        if result.returncode == 0:
            print("Data scraping completed successfully!")
            return True
        else:
            print(f"Data scraping failed with return code: {result.returncode}")
            return False
            
    except Exception as e:
        print(f"Error running main.py: {e}")
        return False

def run_data_processor(date_string):
    """Execute the map.py script to process the downloaded data."""
    print("\n=== STEP 2: Running Data Processor ===")
    print(f"Executing map.py to process data for period: {date_string}")
    
    try:
        # Run map.py with the date parameter
        result = subprocess.run([sys.executable, "map.py", date_string], 
                              capture_output=True, 
                              text=True, 
                              cwd=os.path.dirname(os.path.abspath(__file__)))
        
        print("STDOUT:", result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        if result.returncode == 0:
            print("Data processing completed successfully!")
            return True
        else:
            print(f"Data processing failed with return code: {result.returncode}")
            return False
            
    except Exception as e:
        print(f"Error running map.py: {e}")
        return False

def main():
    """Main orchestrator function that coordinates the entire process."""
    print("PEMD Data Orchestrator - Automated Monthly Data Processing")
    print("=" * 70)
    
    # Calculate previous month information
    prev_year, prev_month, prev_month_str = get_previous_month_info()
    
    # Get the number of days in the previous month for display
    num_days_in_prev_month = calendar.monthrange(prev_year, prev_month)[1]
    from_date_display = date(prev_year, prev_month, 1).strftime("%d/%m/%Y")
    to_date_display = date(prev_year, prev_month, num_days_in_prev_month).strftime("%d/%m/%Y")
    
    print(f"Target Period: {from_date_display} to {to_date_display} ({prev_month_str})")
    print(f"Working Directory: {os.path.dirname(os.path.abspath(__file__))}")
    print()
    
    # Step 1: Run the data scraper
    scraper_success = run_data_scraper()
    
    if not scraper_success:
        print("\nORCHESTRATION FAILED: Data scraping step failed.")
        print("Please check the error messages above and try again.")
        sys.exit(1)
    
    # Step 2: Run the data processor
    processor_success = run_data_processor(prev_month_str)
    
    if not processor_success:
        print("\nORCHESTRATION FAILED: Data processing step failed.")
        print("Please check the error messages above and try again.")
        sys.exit(1)
    
    # Success!
    print("\n" + "=" * 70)
    print("ORCHESTRATION COMPLETED SUCCESSFULLY!")
    print("=" * 70)
    print(f"Downloaded FIPI and LIPI data for {prev_month_str}")
    print(f"Processed and mapped data to PEMD format")
    print(f"Final output saved as: PEMD_DATA_FINAL_OUTPUT.csv")
    print("\nAll tasks completed successfully!")

if __name__ == "__main__":
    main()