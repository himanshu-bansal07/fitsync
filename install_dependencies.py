#!/usr/bin/env python3
"""
Installation script to handle dependencies more robustly
"""
import subprocess
import sys

def run_command(command):
    """Run a command and return success status"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        print(f"Command: {command}")
        print(f"Exit code: {result.returncode}")
        if result.stdout:
            print(f"Output: {result.stdout}")
        if result.stderr:
            print(f"Error: {result.stderr}")
        return result.returncode == 0
    except Exception as e:
        print(f"Error running command: {e}")
        return False

def main():
    """Main installation function"""
    print("Starting dependency installation...")
    
    # Upgrade pip first
    print("Upgrading pip...")
    if not run_command(f"{sys.executable} -m pip install --upgrade pip"):
        print("Warning: Failed to upgrade pip")
    
    # Install requirements with --no-cache-dir to avoid caching issues
    print("Installing requirements...")
    if not run_command(f"{sys.executable} -m pip install -r requirements.txt --no-cache-dir"):
        print("Warning: Failed to install requirements")
        return False
    
    print("Installation completed successfully!")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
