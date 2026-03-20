#!/usr/bin/env python3
import os
import sys
import time
import subprocess
import threading
import psutil

def monitor_game():
    """Monitor and restart game if closed"""
    game_path = r"D:\Game\Back door\cyber_2048.py"
    python_exe = sys.executable
    
    while True:
        try:
            # Check if game is already running
            game_running = False
            for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
                try:
                    cmdline = ' '.join(proc.info['cmdline'] or [])
                    if 'cyber_2048.py' in cmdline and proc.info['name'] == 'python.exe':
                        game_running = True
                        break
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    continue
            
            # Start game if not running
            if not game_running:
                print("Starting Cyber 2048...")
                process = subprocess.Popen([python_exe, game_path])
                print("Game started, monitoring...")
            
            # Check every 10 seconds
            time.sleep(10)
            
        except Exception as e:
            print(f"Error in monitor: {e}")
            time.sleep(5)

if __name__ == "__main__":
    # Run in background
    thread = threading.Thread(target=monitor_game, daemon=True)
    thread.start()
    
    # Keep process alive
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        pass
