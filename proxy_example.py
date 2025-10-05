#!/usr/bin/env python3
"""
Example script showing how to use proxies with the automation script.
This demonstrates different ways to rotate IP addresses for testing.
"""

import random
import time
from automate_login import setup_driver, attempt_signup

def test_with_proxies():
    """Example of how to use different proxies for testing"""
    
    # Example proxy configurations
    # Replace these with real proxy servers
    proxies = [
        # Free proxy examples (these may not work, just for demonstration)
        {"type": "http", "host": "8.8.8.8", "port": "8080"},
        {"type": "http", "host": "1.1.1.1", "port": "8080"},
        {"type": "socks5", "host": "127.0.0.1", "port": "1080"},
        None  # No proxy
    ]
    
    # Test data
    test_email = "test@example.com"
    test_phone = "1234567890"
    test_url = "https://withspec.com?ref_id=V1MTCUC3C"
    
    for i, proxy in enumerate(proxies):
        print(f"\n--- Test {i+1} with proxy: {proxy} ---")
        
        try:
            # Setup driver with proxy
            driver = setup_driver(proxy=proxy)
            
            # Test IP by visiting a service that shows your IP
            driver.get("https://httpbin.org/ip")
            time.sleep(2)
            
            # Get the IP address from the page
            ip_element = driver.find_element("tag name", "pre")
            current_ip = ip_element.text
            print(f"Current IP: {current_ip}")
            
            # Now test the actual signup
            print("Testing signup...")
            result = attempt_signup(driver, test_email, test_phone, test_url)
            print(f"Signup result: {'Success' if result else 'Failed'}")
            
            driver.quit()
            
        except Exception as e:
            print(f"Error with proxy {proxy}: {e}")
            continue
        
        # Wait between tests
        time.sleep(2)

def test_with_random_proxy():
    """Example of using a random proxy for each request"""
    
    # List of proxy servers (replace with real ones)
    proxy_list = [
        {"type": "http", "host": "proxy1.example.com", "port": "8080"},
        {"type": "http", "host": "proxy2.example.com", "port": "8080"},
        {"type": "socks5", "host": "proxy3.example.com", "port": "1080"},
        None  # No proxy option
    ]
    
    # Simulate processing multiple signups with different IPs
    for i in range(3):
        # Pick a random proxy
        proxy = random.choice(proxy_list)
        print(f"\n--- Signup {i+1} with random proxy: {proxy} ---")
        
        try:
            driver = setup_driver(proxy=proxy)
            
            # Check IP
            driver.get("https://httpbin.org/ip")
            time.sleep(1)
            ip_element = driver.find_element("tag name", "pre")
            current_ip = ip_element.text
            print(f"Using IP: {current_ip}")
            
            # Test signup
            result = attempt_signup(driver, f"test{i}@example.com", f"123456789{i}", "https://withspec.com?ref_id=V1MTCUC3C")
            print(f"Result: {'Success' if result else 'Failed'}")
            
            driver.quit()
            
        except Exception as e:
            print(f"Error: {e}")
            continue

if __name__ == "__main__":
    print("Proxy Testing Examples")
    print("=" * 50)
    
    print("\n1. Testing with different proxies:")
    test_with_proxies()
    
    print("\n2. Testing with random proxy selection:")
    test_with_random_proxy()
