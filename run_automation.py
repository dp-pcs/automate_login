#!/usr/bin/env python3
"""
Simplified automation runner with explicit output
"""

import sys
import os

# Force output to be visible
sys.stdout.flush()
sys.stderr.flush()

print("=== AUTOMATION PROGRAM STARTING ===")
print("This program will automate signups using your CSV data")
print("Press Ctrl+C to stop at any time")
print()

try:
    # Import and run the main program
    from automate_login import main
    print("Starting automation process...")
    main()
    print("Automation completed!")
    
except KeyboardInterrupt:
    print("\nAutomation stopped by user")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
