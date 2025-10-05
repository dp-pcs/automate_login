#!/bin/bash

echo "=== AUTOMATION STARTUP SCRIPT ==="
echo "Starting automation program..."
echo

# Check if Python is working
echo "Testing Python..."
/Library/Frameworks/Python.framework/Versions/3.12/bin/python3 -c "print('Python is working')" || {
    echo "Python test failed"
    exit 1
}

# Check if Chrome is available
echo "Checking Chrome..."
if [ -f "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" ]; then
    echo "✓ Chrome found"
else
    echo "✗ Chrome not found"
    exit 1
fi

# Check if CSV exists
echo "Checking CSV file..."
if [ -f "logins.csv" ]; then
    echo "✓ CSV file found"
    ROWS=$(wc -l < logins.csv)
    echo "✓ CSV has $ROWS rows"
else
    echo "✗ CSV file not found"
    exit 1
fi

echo
echo "Starting automation program..."
echo "You should see Chrome browser open and start working..."
echo "Press Ctrl+C to stop"
echo

# Run the automation
/Library/Frameworks/Python.framework/Versions/3.12/bin/python3 automate_login.py
