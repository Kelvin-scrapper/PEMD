import undetected_chromedriver as uc
import time
import os
import random
from datetime import date
import calendar
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains

def fetch_previous_month_data():
    """
    This script fully automates the process:
    1. Dynamically calculates the start and end dates of the previous month.
    2. Navigates to the LIPI page.
    3. Enters the calculated dates into the form.
    4. Searches and exports the data to a dedicated 'downloads' folder.
    """
    driver = None
    try:
        # --- NEW: DYNAMIC DATE CALCULATION ---
        today = date.today()
        # Determine the year and month of the previous month
        if today.month == 1:
            last_month_year = today.year - 1
            last_month = 12
        else:
            last_month_year = today.year
            last_month = today.month - 1
        
        # Get the number of days in the last month (handles leap years)
        num_days_in_last_month = calendar.monthrange(last_month_year, last_month)[1]

        # Create the date strings in DD/MM/YYYY format
        from_date_str = date(last_month_year, last_month, 1).strftime("%d/%m/%Y")
        to_date_str = date(last_month_year, last_month, num_days_in_last_month).strftime("%d/%m/%Y")

        print(f"AUTOMATION: Today is {today.strftime('%d/%m/%Y')}.")
        print(f"AUTOMATION: The script will fetch data for the period: {from_date_str} to {to_date_str}")
        # --- END OF DATE CALCULATION ---

        # --- Setup Download Folder ---
        script_dir = os.path.dirname(os.path.abspath(__file__))
        download_folder = os.path.join(script_dir, "downloads")
        if not os.path.exists(download_folder):
            os.makedirs(download_folder)
        
        options = uc.ChromeOptions()
        prefs = {"download.default_directory": download_folder, "download.prompt_for_download": False}
        options.add_experimental_option("prefs", prefs)
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--disable-extensions")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        
        # 1. Initialize Browser
        print("Initializing undetected Chrome browser...")
        driver = uc.Chrome(use_subprocess=True, options=options)
        driver.maximize_window()
        
        # Add human-like behavior
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        # Random delay before starting
        time.sleep(random.uniform(2, 4))

        # Navigate and get to the LIPI page
        url = "https://www.nccpl.com.pk/"
        print(f"Navigating to {url}...")
        driver.get(url)
        
        # Wait for page to load completely
        time.sleep(random.uniform(3, 5))
        
        wait = WebDriverWait(driver, 30)
        actions = ActionChains(driver)
        
        # Human-like navigation with delays
        menu_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='#a70']")))
        actions.move_to_element(menu_link).pause(random.uniform(0.5, 1.5)).click().perform()
        time.sleep(random.uniform(1, 2))
        
        portfolio_inv_element = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@id='a70']//a[contains(text(), 'Portfolio Investments')]")))
        actions.move_to_element(portfolio_inv_element).pause(random.uniform(0.5, 1)).perform()
        time.sleep(random.uniform(1, 2))
        
        # Try multiple approaches to click LIPI link
        try:
            lipi_element = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='https://www.nccpl.com.pk/en/portfolio-investments/lipi']")))
            actions.move_to_element(lipi_element).pause(random.uniform(0.5, 1)).click().perform()
        except:
            # Fallback: try JavaScript click
            lipi_element = driver.find_element(By.XPATH, "//a[@href='https://www.nccpl.com.pk/en/portfolio-investments/lipi']")
            driver.execute_script("arguments[0].click();", lipi_element)
        
        time.sleep(random.uniform(3, 5))
        print("Successfully navigated to the LIPI page.")
        
        # 2. Enter the calculated dates into the form
        print("Waiting for page to load and entering calculated dates...")
        time.sleep(random.uniform(2, 4))  # Wait for page elements to load
        
        # Human-like date input
        from_date_input = wait.until(EC.visibility_of_element_located((By.ID, "popupDatepicker")))
        actions.move_to_element(from_date_input).pause(random.uniform(0.5, 1)).click().perform()
        time.sleep(random.uniform(0.5, 1))
        from_date_input.clear()
        time.sleep(random.uniform(0.3, 0.7))
        
        # Type date character by character with human-like delays
        for char in from_date_str:
            from_date_input.send_keys(char)
            time.sleep(random.uniform(0.05, 0.15))
        
        time.sleep(random.uniform(0.5, 1))
        
        # Second date input
        to_date_input = driver.find_element(By.ID, "popupDatepicker2")
        actions.move_to_element(to_date_input).pause(random.uniform(0.5, 1)).click().perform()
        time.sleep(random.uniform(0.5, 1))
        to_date_input.clear()
        time.sleep(random.uniform(0.3, 0.7))
        
        # Type second date character by character
        for char in to_date_str:
            to_date_input.send_keys(char)
            time.sleep(random.uniform(0.05, 0.15))
        
        time.sleep(random.uniform(0.5, 1))
        
        # Click elsewhere to remove focus - more human-like
        body_element = driver.find_element(By.TAG_NAME, "body")
        actions.move_to_element(body_element).pause(random.uniform(0.2, 0.5)).click().perform()
        time.sleep(random.uniform(1, 2))
        
        print(f"   -> Dates set from '{from_date_str}' to '{to_date_str}'.")

        # 3. Click the "Search" button - Target the form submit button specifically
        print("Clicking the 'Search' button...")
        
        # Target the specific search button in the form near the date inputs
        search_button_selectors = [
            (By.XPATH, "//form[@class='form-inline']//button[@name='search']"),
            (By.XPATH, "//form[contains(@class, 'form-inline')]//button[@type='submit']"),
            (By.XPATH, "//button[@type='submit'][@name='search'][@class='search_btn']"),
            (By.CSS_SELECTOR, "form.form-inline button[name='search']"),
            (By.CSS_SELECTOR, "button.search_btn[type='submit']")
        ]
        
        search_button = None
        for selector_type, selector_value in search_button_selectors:
            try:
                search_elements = driver.find_elements(selector_type, selector_value)
                if search_elements:
                    search_button = search_elements[0]
                    print(f"Found search button using {selector_type}: {selector_value}")
                    break
            except:
                continue
        
        if search_button:
            # Scroll to the search button to ensure it's visible
            driver.execute_script("arguments[0].scrollIntoView(true);", search_button)
            time.sleep(random.uniform(0.5, 1))
            
            try:
                # Method 1: JavaScript click (most reliable for submit buttons)
                driver.execute_script("arguments[0].click();", search_button)
                print("   -> Search button clicked using JavaScript")
            except:
                try:
                    # Method 2: ActionChains click
                    actions.move_to_element(search_button).pause(random.uniform(0.5, 1.5)).perform()
                    time.sleep(random.uniform(0.3, 0.8))
                    actions.click(search_button).perform()
                    print("   -> Search button clicked using ActionChains")
                except:
                    try:
                        # Method 3: Direct click
                        search_button.click()
                        print("   -> Search button clicked using direct click")
                    except Exception as e:
                        print(f"   -> All click methods failed: {e}")
        else:
            print("   -> Could not find search button!")
            driver.save_screenshot("search_button_debug.png")
            print(f"Debug screenshot saved to: {os.path.abspath('search_button_debug.png')}")
        
        # Wait for page to reload with new data
        print("Waiting for page to reload with filtered data...")
        time.sleep(random.uniform(6, 10))  # Wait longer for page to fully process
        
        # 4. Wait for results and click "Export"
        print("Page should be reloaded. Now looking for 'Export' button...")
        
        # First, wait for the data table to be visible (indicates page has loaded)
        print("Waiting for data table to load...")
        try:
            table_element = wait.until(EC.presence_of_element_located((By.ID, "tbl")))
            print("Data table found, page has loaded successfully.")
        except TimeoutException:
            print("Data table not found, but continuing...")
        
        # Scroll down slowly to find export button (it's just below the data table)
        print("Scrolling down slowly to find export button...")
        driver.execute_script("window.scrollBy(0, 500);")  # Scroll down 500 pixels instead of all the way
        time.sleep(1)
        
        # Try to find export button with multiple attempts
        export_link = None
        for attempt in range(3):
            try:
                print(f"Attempt {attempt + 1}: Looking for export button...")
                export_link = wait.until(EC.presence_of_element_located((By.ID, "export")))
                print("Export button found! Checking if it's clickable...")
                
                # Check if the button is clickable
                export_link = wait.until(EC.element_to_be_clickable((By.ID, "export")))
                print("Export button is clickable!")
                break
                
            except TimeoutException:
                print(f"Attempt {attempt + 1} failed. Scrolling a bit more and trying again...")
                driver.execute_script("window.scrollBy(0, 300);")  # Scroll down another 300 pixels
                time.sleep(1)
                continue
        
        if export_link is None:
            # Take screenshot for debugging
            debug_screenshot = os.path.join(download_folder, f"debug_no_export_button_{int(time.time())}.png")
            driver.save_screenshot(debug_screenshot)
            print(f"Debug screenshot saved: {debug_screenshot}")
            raise Exception("Could not find export button after 3 attempts")
        
        # Human-like export click
        actions.move_to_element(export_link).pause(random.uniform(0.5, 1)).perform()
        time.sleep(random.uniform(0.5, 1))
        actions.click(export_link).perform()
        
        print("   -> Export clicked. File download has started.")

        # 5. Wait for the download to complete
        print("Waiting for 15 seconds to allow the file to download...")
        time.sleep(15)
        print("   -> LIPI download should be complete.")

        # 6. Now download FIPI data
        print("\n--- Starting FIPI data download ---")
        
        # Click on FIPI tab
        print("Clicking on FIPI tab...")
        fipi_selectors = [
            (By.XPATH, "//a[@href='https://www.nccpl.com.pk/en/portfolio-investments/fipi']"),
            (By.XPATH, "//ul[@class='nav nav-tabs']//a[contains(@href, 'fipi') and not(contains(@href, 'normal')) and not(contains(@href, 'sector'))]"),
            (By.XPATH, "//a[text()='FIPI' and contains(@href, '/fipi')]")
        ]
        
        fipi_link = None
        for selector_type, selector_value in fipi_selectors:
            try:
                fipi_elements = driver.find_elements(selector_type, selector_value)
                if fipi_elements:
                    fipi_link = fipi_elements[0]
                    print(f"Found FIPI link using {selector_type}: {selector_value}")
                    break
            except:
                continue
        
        if fipi_link:
            # Try multiple approaches to click FIPI link
            try:
                # Try ActionChains first
                actions.move_to_element(fipi_link).pause(random.uniform(0.5, 1.5)).perform()
                time.sleep(random.uniform(0.5, 1))
                actions.click(fipi_link).perform()
                print("Successfully clicked FIPI tab using ActionChains.")
            except:
                try:
                    # Fallback: try JavaScript click
                    driver.execute_script("arguments[0].click();", fipi_link)
                    print("Successfully clicked FIPI tab using JavaScript.")
                except:
                    # Fallback: try direct navigation
                    fipi_url = "https://www.nccpl.com.pk/en/portfolio-investments/fipi"
                    driver.get(fipi_url)
                    print("Successfully navigated to FIPI page directly.")
            
            time.sleep(random.uniform(3, 5))
            
            # Repeat the same process for FIPI
            print("Entering dates for FIPI...")
            time.sleep(random.uniform(2, 4))
            
            # Enter dates for FIPI
            from_date_input_fipi = wait.until(EC.visibility_of_element_located((By.ID, "popupDatepicker")))
            actions.move_to_element(from_date_input_fipi).pause(random.uniform(0.5, 1)).click().perform()
            time.sleep(random.uniform(0.5, 1))
            from_date_input_fipi.clear()
            time.sleep(random.uniform(0.3, 0.7))
            
            for char in from_date_str:
                from_date_input_fipi.send_keys(char)
                time.sleep(random.uniform(0.05, 0.15))
            
            time.sleep(random.uniform(0.5, 1))
            
            to_date_input_fipi = driver.find_element(By.ID, "popupDatepicker2")
            actions.move_to_element(to_date_input_fipi).pause(random.uniform(0.5, 1)).click().perform()
            time.sleep(random.uniform(0.5, 1))
            to_date_input_fipi.clear()
            time.sleep(random.uniform(0.3, 0.7))
            
            for char in to_date_str:
                to_date_input_fipi.send_keys(char)
                time.sleep(random.uniform(0.05, 0.15))
            
            time.sleep(random.uniform(0.5, 1))
            body_element = driver.find_element(By.TAG_NAME, "body")
            actions.move_to_element(body_element).pause(random.uniform(0.2, 0.5)).click().perform()
            time.sleep(random.uniform(1, 2))
            
            print(f"   -> FIPI dates set from '{from_date_str}' to '{to_date_str}'.")
            
            # Click FIPI Search button
            print("Clicking FIPI 'Search' button...")
            fipi_search_selectors = [
                (By.XPATH, "//form[@class='form-inline']//button[@name='search']"),
                (By.XPATH, "//form[contains(@class, 'form-inline')]//button[@type='submit']"),
                (By.CSS_SELECTOR, "button.search_btn[type='submit']")
            ]
            
            fipi_search_button = None
            for selector_type, selector_value in fipi_search_selectors:
                try:
                    search_elements = driver.find_elements(selector_type, selector_value)
                    if search_elements:
                        fipi_search_button = search_elements[0]
                        break
                except:
                    continue
            
            if fipi_search_button:
                driver.execute_script("arguments[0].scrollIntoView(true);", fipi_search_button)
                time.sleep(random.uniform(0.5, 1))
                driver.execute_script("arguments[0].click();", fipi_search_button)
                print("   -> FIPI Search button clicked")
                
                # Wait for FIPI page to reload
                print("Waiting for FIPI page to reload with filtered data...")
                time.sleep(random.uniform(6, 10))
                
                # Click FIPI Export
                print("Looking for FIPI 'Export' button...")
                
                # First, wait for FIPI data table to be visible
                print("Waiting for FIPI data table to load...")
                try:
                    table_element = wait.until(EC.presence_of_element_located((By.ID, "tbl")))
                    print("FIPI data table found, page has loaded successfully.")
                except TimeoutException:
                    print("FIPI data table not found, but continuing...")
                
                # Scroll down slowly to find FIPI export button (it's just below the data table)
                print("Scrolling down slowly to find FIPI export button...")
                driver.execute_script("window.scrollBy(0, 500);")  # Scroll down 500 pixels instead of all the way
                time.sleep(1)
                
                # Try to find FIPI export button with multiple attempts
                fipi_export_link = None
                for attempt in range(3):
                    try:
                        print(f"FIPI Attempt {attempt + 1}: Looking for export button...")
                        fipi_export_link = wait.until(EC.presence_of_element_located((By.ID, "export")))
                        print("FIPI Export button found! Checking if it's clickable...")
                        
                        # Check if the button is clickable
                        fipi_export_link = wait.until(EC.element_to_be_clickable((By.ID, "export")))
                        print("FIPI Export button is clickable!")
                        break
                        
                    except TimeoutException:
                        print(f"FIPI Attempt {attempt + 1} failed. Scrolling a bit more and trying again...")
                        driver.execute_script("window.scrollBy(0, 300);")  # Scroll down another 300 pixels
                        time.sleep(1)
                        continue
                
                if fipi_export_link is None:
                    # Take screenshot for debugging
                    debug_screenshot = os.path.join(download_folder, f"debug_no_fipi_export_button_{int(time.time())}.png")
                    driver.save_screenshot(debug_screenshot)
                    print(f"FIPI Debug screenshot saved: {debug_screenshot}")
                    raise Exception("Could not find FIPI export button after 3 attempts")
                actions.move_to_element(fipi_export_link).pause(random.uniform(0.5, 1)).perform()
                time.sleep(random.uniform(0.5, 1))
                actions.click(fipi_export_link).perform()
                print("   -> FIPI Export clicked. File download has started.")
                
                # Wait for FIPI download
                print("Waiting for 15 seconds to allow FIPI file to download...")
                time.sleep(15)
                print("   -> FIPI download should be complete.")
            else:
                print("   -> Could not find FIPI search button!")
        else:
            print("   -> Could not find FIPI link!")

        print("\nSUCCESS! The script has finished downloading both LIPI and FIPI data.")

    except TimeoutException:
        print("\nERROR: A timeout occurred. The script could not find an element in time.")
        try:
            screenshot_path = "error_screenshot.png"
            driver.save_screenshot(screenshot_path)
            print(f"A screenshot has been saved to: {os.path.abspath(screenshot_path)}")
        except Exception as e:
            print(f"Could not save screenshot: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        if driver:
            print("Closing the browser.")
            driver.quit()

if __name__ == "__main__":
    fetch_previous_month_data()