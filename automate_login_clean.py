#!/usr/bin/env python3
"""
Clean automation script for signup automation with proper syntax and formatting.
"""

import time
import csv
import os
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('automation.log'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

def setup_driver(proxy=None):
    """Setup Chrome driver with options and optional proxy"""
    logger = logging.getLogger(__name__)
    
    try:
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--disable-web-security")
        chrome_options.add_argument("--disable-features=VizDisplayCompositor")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Add proxy if provided
        if proxy:
            if proxy.get('type') == 'http':
                chrome_options.add_argument(f"--proxy-server=http://{proxy['host']}:{proxy['port']}")
            elif proxy.get('type') == 'socks5':
                chrome_options.add_argument(f"--proxy-server=socks5://{proxy['host']}:{proxy['port']}")
            logger.info(f"✓ Using proxy: {proxy['host']}:{proxy['port']} ({proxy['type']})")
        
        # Use webdriver-manager to automatically handle Chrome driver
        service = Service(ChromeDriverManager().install())
        chrome_options.binary_location = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        logger.info("Chrome driver setup successful")
        return driver
        
    except Exception as e:
        logger.error(f"Failed to setup Chrome driver: {str(e)}")
        raise

def read_csv_data(csv_file):
    """Read data from CSV file"""
    data = []
    with open(csv_file, 'r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) >= 3:  # New format: email, phone, url
                data.append({
                    'email': row[0].strip(),
                    'phone': row[1].strip(),
                    'url': row[2].strip(),
                    'status': row[3].strip() if len(row) > 3 else 'pending'
                })
    return data

def update_csv_status(csv_file, row_index, status):
    """Update the status in the CSV file"""
    with open(csv_file, 'r', newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        rows = list(reader)
    
    if row_index < len(rows):
        if len(rows[row_index]) == 3:
            rows[row_index].append(status)
        else:
            rows[row_index][3] = status
    
    with open(csv_file, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(rows)

def attempt_signup(driver, email, phone, url):
    """Attempt to sign up for the service"""
    logger = logging.getLogger(__name__)
    
    try:
        logger.info(f"Attempting signup for {email} at {url}")
        driver.get(url)
        
        # Wait for page to load
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        
        # Click the "Sign Up Now" button
        signup_clicked = False
        try:
            wait = WebDriverWait(driver, 15)
            sign_up_button = wait.until(
                EC.element_to_be_clickable((
                    By.XPATH,
                    "(//button[contains(., 'Sign Up Now')] | //a[contains(., 'Sign Up Now')])[1]"
                ))
            )
            sign_up_button.click()
            signup_clicked = True
            logger.info("✓ Initial signup button clicked using element_to_be_clickable")
        except TimeoutException:
            logger.info("Sign Up Now button not found, trying alternative selectors")
            # Try alternative selectors
            alternative_selectors = [
                "//button[contains(., 'Sign Up')]",
                "//a[contains(., 'Sign Up')]",
                "//button[contains(., 'Join')]",
                "//a[contains(., 'Join')]"
            ]
            
            for selector in alternative_selectors:
                try:
                    signup_button = driver.find_element(By.XPATH, selector)
                    signup_button.click()
                    signup_clicked = True
                    logger.info(f"✓ Alternative signup button clicked: {selector}")
                    break
                except NoSuchElementException:
                    continue
        
        if not signup_clicked:
            logger.info("No signup button found, proceeding to look for form fields directly")
        
        # Wait for modal/form to appear and check for iframes
        iframe_found = False
        try:
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "iframe"))
            )
            logger.info("✓ Iframe detected")
            
            time.sleep(3)
            
            iframes = driver.find_elements(By.TAG_NAME, "iframe")
            for i, iframe in enumerate(iframes):
                try:
                    driver.switch_to.frame(iframe)
                    try:
                        WebDriverWait(driver, 5).until(
                            EC.presence_of_element_located((By.TAG_NAME, "input"))
                        )
                        inputs = driver.find_elements(By.TAG_NAME, "input")
                        if len(inputs) > 0:
                            logger.info(f"✓ Found {len(inputs)} input fields in iframe {i+1}")
                            iframe_found = True
                            break
                    except TimeoutException:
                        logger.info(f"No input fields found in iframe {i+1}")
                    driver.switch_to.default_content()
                except Exception as e:
                    logger.info(f"Error checking iframe {i+1}: {e}")
                    driver.switch_to.default_content()
            
            if not iframe_found:
                logger.warning("No iframe with form fields found")
                return False
                
        except TimeoutException:
            logger.warning("No iframe found, trying regular modal detection")
            try:
                WebDriverWait(driver, 5).until(
                    EC.any_of(
                        EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email'], input[name='email'], input[type='tel'], input[name='phone']")),
                        EC.presence_of_element_located((By.CSS_SELECTOR, ".modal, .popup, .overlay, .dialog")),
                        EC.presence_of_element_located((By.CSS_SELECTOR, "[id='overlay']"))
                    )
                )
                logger.info("✓ Modal/form appeared")
            except TimeoutException:
                logger.info("Modal didn't appear, continuing anyway")
        
        # Fill email field
        email_filled = False
        try:
            email_selectors_iframe = [
                "input[name='email']",
                "input[placeholder='you@example.com']",
                "input[type='text'][name='email']"
            ]
            
            for selector in email_selectors_iframe:
                try:
                    logger.info(f"Trying email selector in iframe: {selector}")
                    email_field = WebDriverWait(driver, 3).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    email_field.clear()
                    email_field.send_keys(email)
                    logger.info(f"✓ Email field found and filled with: {email} using selector: {selector}")
                    email_filled = True
                    break
                except TimeoutException:
                    continue
                except Exception as e:
                    logger.info(f"Error with email selector {selector}: {e}")
                    continue
            
            if not email_filled:
                all_inputs = driver.find_elements(By.TAG_NAME, "input")
                for inp in all_inputs:
                    try:
                        name = inp.get_attribute("name")
                        placeholder = inp.get_attribute("placeholder")
                        if "email" in (name or "").lower() or "email" in (placeholder or "").lower():
                            inp.clear()
                            inp.send_keys(email)
                            logger.info(f"✓ Email field filled using fallback: {email}")
                            email_filled = True
                            break
                    except:
                        continue
        
        except Exception as e:
            logger.error(f"Error filling email field: {e}")
        
        if not email_filled:
            logger.error("Could not find email field in iframe")
            return False

        # Try to select country code (optional)
        try:
            from selenium.webdriver.support.ui import Select
            country_dropdown = driver.find_element(By.CSS_SELECTOR, 'select[aria-haspopup="menu"]')
            select = Select(country_dropdown)
            select.select_by_visible_text("United States +1")
            logger.info("✓ Country code selected: United States +1")
        except Exception as e:
            logger.info(f"No country code dropdown found or selection failed: {e}")

        # Fill phone field
        phone_filled = False
        try:
            phone_selectors_iframe = [
                "input[name='phone']",
                "input[placeholder='123 456 7890']",
                "input[type='text'][name='phone']"
            ]
            
            for selector in phone_selectors_iframe:
                try:
                    logger.info(f"Trying phone selector in iframe: {selector}")
                    phone_field = WebDriverWait(driver, 3).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    phone_field.clear()
                    phone_field.send_keys(phone)
                    logger.info(f"✓ Phone field found and filled with: {phone} using selector: {selector}")
                    phone_filled = True
                    break
                except TimeoutException:
                    continue
                except Exception as e:
                    logger.info(f"Error with phone selector {selector}: {e}")
                    continue
            
            if not phone_filled:
                all_inputs = driver.find_elements(By.TAG_NAME, "input")
                for inp in all_inputs:
                    try:
                        name = inp.get_attribute("name")
                        placeholder = inp.get_attribute("placeholder")
                        if "phone" in (name or "").lower() or "phone" in (placeholder or "").lower():
                            inp.clear()
                            inp.send_keys(phone)
                            logger.info(f"✓ Phone field filled using fallback: {phone}")
                            phone_filled = True
                            break
                    except:
                        continue
        
        except Exception as e:
            logger.error(f"Error filling phone field: {e}")
        
        if not phone_filled:
            logger.error("Could not find phone field in iframe")
            return False
        
        # Submit the form
        submit_clicked = False
        submit_selectors = [
            "button[type='submit']",
            "input[type='submit']",
            "button",
            "input[type='button']"
        ]
        
        for selector in submit_selectors:
            try:
                submit_button = driver.find_element(By.CSS_SELECTOR, selector)
                submit_button.click()
                submit_clicked = True
                logger.info(f"✓ Submit button clicked using CSS selector: {selector}")
                break
            except NoSuchElementException:
                continue
        
        # If CSS selectors didn't work, try XPath selectors
        if not submit_clicked:
            xpath_selectors = [
                "//button[contains(text(), 'Submit')]",
                "//button[contains(text(), 'Sign Up')]",
                "//button[contains(text(), 'Join')]",
                "//button[contains(text(), 'Register')]",
                "//button[contains(text(), 'Request Invite')]"
            ]
            
            for xpath in xpath_selectors:
                try:
                    submit_button = driver.find_element(By.XPATH, xpath)
                    submit_button.click()
                    submit_clicked = True
                    logger.info(f"✓ Submit button clicked using XPath: {xpath}")
                    break
                except NoSuchElementException:
                    continue
        
        if not submit_clicked:
            logger.warning("⚠ Could not find submit button")
            return False
        
        # Switch back to main frame
        try:
            driver.switch_to.default_content()
            logger.info("✓ Switched back to main frame")
        except Exception as e:
            logger.info(f"Note: Could not switch back to main frame: {e}")
        
        # Wait for confirmation
        time.sleep(3)
        
        # Check for success indicators
        success_indicators = [
            "thank you",
            "success", 
            "welcome",
            "confirmation",
            "registered"
        ]
        
        page_text = driver.page_source.lower()
        for indicator in success_indicators:
            if indicator in page_text:
                logger.info(f"✓ Success indicator found: {indicator}")
                return True
        
        # Check for error indicators
        error_indicators = ["error", "invalid", "failed", "incorrect", "wrong"]
        for indicator in error_indicators:
            if indicator in page_text:
                logger.warning(f"⚠ Error indicator found: {indicator}")
                return False
        
        # If we got here and no clear error, assume success
        logger.info("✓ Signup completed successfully")
        return True
        
    except Exception as e:
        logger.error(f"✗ Signup failed: {str(e)}")
        return False

def main():
    """Main function to process all rows"""
    logger = setup_logging()
    logger.info("Starting automation process")
    
    csv_file = "logins.csv"
    
    if not os.path.exists(csv_file):
        logger.error(f"Error: {csv_file} not found!")
        return
    
    # Read CSV data
    try:
        data = read_csv_data(csv_file)
        logger.info(f"Found {len(data)} rows in CSV")
    except Exception as e:
        logger.error(f"Failed to read CSV file: {str(e)}")
        return
    
    # Setup driver
    try:
        driver = setup_driver(proxy=None)
    except Exception as e:
        logger.error(f"Failed to setup driver: {str(e)}")
        return
    
    success_count = 0
    failed_count = 0
    skipped_count = 0
    consecutive_failures = 0
    max_consecutive_failures = 3
    
    try:
        for idx, row in enumerate(data):
            # Skip if already complete
            if row['status'].lower() == 'complete':
                logger.info(f"Row {idx + 1}: Already complete, skipping")
                skipped_count += 1
                continue
            
            logger.info(f"\n--- Processing Row {idx + 1} ---")
            logger.info(f"Email: {row['email']}")
            logger.info(f"Phone: {row['phone']}")
            logger.info(f"URL: {row['url']}")
            
            # Attempt signup
            try:
                result = attempt_signup(driver, row['email'], row['phone'], row['url'])
                
                if result == True:
                    update_csv_status(csv_file, idx, 'complete')
                    logger.info(f"✓ Row {idx + 1} marked as complete")
                    success_count += 1
                    consecutive_failures = 0
                elif result == "no_signup_available":
                    update_csv_status(csv_file, idx, 'no_signup_available')
                    logger.info(f"⚠ Row {idx + 1} marked as no signup available")
                    skipped_count += 1
                    consecutive_failures = 0
                else:
                    update_csv_status(csv_file, idx, 'failed')
                    logger.warning(f"✗ Row {idx + 1} marked as failed")
                    failed_count += 1
                    consecutive_failures += 1
                    
                    if consecutive_failures >= max_consecutive_failures:
                        logger.error(f"⚠ Stopping automation: {consecutive_failures} consecutive failures detected")
                        logger.error("This might indicate a problem with the website or selectors")
                        break
                    
            except Exception as e:
                logger.error(f"Error processing row {idx + 1}: {str(e)}")
                update_csv_status(csv_file, idx, 'error')
                failed_count += 1
            
            # Small delay between attempts
            time.sleep(2)
    
    except KeyboardInterrupt:
        logger.warning("\n⚠ Process interrupted by user")
    except Exception as e:
        logger.error(f"✗ Unexpected error: {str(e)}")
    finally:
        try:
            driver.quit()
            logger.info("✓ Browser closed")
        except:
            pass
        
        # Summary
        logger.info(f"\n=== PROCESSING SUMMARY ===")
        logger.info(f"Total rows: {len(data)}")
        logger.info(f"Successful: {success_count}")
        logger.info(f"Failed: {failed_count}")
        logger.info(f"Skipped: {skipped_count}")
        logger.info(f"Process completed at {datetime.now()}")

if __name__ == "__main__":
    main()
