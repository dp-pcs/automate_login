#!/usr/bin/env python3

print("=== QUICK TEST ===")
print("Testing basic functionality...")

# Test 1: Basic Python
print("✓ Python is working")

# Test 2: CSV reading
try:
    import csv
    with open('logins.csv', 'r') as f:
        reader = csv.reader(f)
        rows = list(reader)
    print(f"✓ CSV has {len(rows)} rows")
    print(f"✓ First row: {rows[0]}")
except Exception as e:
    print(f"✗ CSV error: {e}")

# Test 3: Selenium import
try:
    from selenium import webdriver
    print("✓ Selenium imported")
except Exception as e:
    print(f"✗ Selenium error: {e}")

print("=== TEST COMPLETE ===")
