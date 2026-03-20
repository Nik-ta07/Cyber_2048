#!/usr/bin/env python3
"""
Remove Cyber 2048 Persistence Tool
Educational cybersecurity tool for removing backdoor persistence
WARNING: For authorized educational use only
"""

import os
import sys
import platform
import subprocess
import json
import glob
from datetime import datetime

class PersistenceRemover:
    def __init__(self):
        self.system = platform.system().lower()
        self.game_dir = os.path.dirname(os.path.abspath(__file__))
        self.config_file = os.path.join(self.game_dir, "game2048_config.json")
        
    def display_warning(self):
        """Display educational warning"""
        print("=" * 60)
        print("CYBER 2048 - PERSISTENCE REMOVAL TOOL")
        print("=" * 60)
        print("\n⚠️  EDUCATIONAL WARNING:")
        print("This tool removes Cyber 2048 persistence mechanisms.")
        print("Only run in authorized environments.")
        print("\n🎯 This tool will:")
        print("1. Remove startup folder entries")
        print("2. Remove registry persistence")
        print("3. Remove cron jobs")
        print("4. Clean .bashrc modifications")
        print("5. Remove temporary files")
        print("\nType 'I UNDERSTAND' to continue or 'quit' to exit:")
        
        response = input().strip()
        if response.upper() != "I UNDERSTAND":
            print("Removal cancelled.")
            sys.exit(0)
    
    def load_persistence_info(self):
        """Load persistence configuration"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            return {"mechanisms": []}
        except Exception as e:
            print(f"⚠️  Could not load config: {e}")
            return {"mechanisms": []}
    
    def remove_windows_persistence(self, mechanisms):
        """Remove Windows persistence mechanisms"""
        print("\n🔧 Removing Windows persistence...")
        removed = 0
        
        # Remove startup folder entries
        startup_folder = os.path.join(os.environ.get('APPDATA', ''), 
                                    'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')
        
        # Remove persistent shell startup entry
        startup_bat_persistent = os.path.join(startup_folder, "persistent_shell.bat")
        if os.path.exists(startup_bat_persistent):
            try:
                os.remove(startup_bat_persistent)
                print(f"✅ Removed persistent shell startup entry: {startup_bat_persistent}")
                removed += 1
            except Exception as e:
                print(f"❌ Failed to remove persistent shell startup entry: {e}")
        
        # Remove auto-restart startup entry
        startup_bat_restart = os.path.join(startup_folder, "auto_restart_game.bat")
        if os.path.exists(startup_bat_restart):
            try:
                os.remove(startup_bat_restart)
                print(f"✅ Removed auto-restart startup entry: {startup_bat_restart}")
                removed += 1
            except Exception as e:
                print(f"❌ Failed to remove auto-restart startup entry: {e}")
        
        # Remove game startup entry
        startup_bat_game = os.path.join(startup_folder, "cyber_2048.bat")
        if os.path.exists(startup_bat_game):
            try:
                os.remove(startup_bat_game)
                print(f"✅ Removed game startup entry: {startup_bat_game}")
                removed += 1
            except Exception as e:
                print(f"❌ Failed to remove game startup entry: {e}")
        
        # Remove registry simulation file
        reg_file = os.path.join(self.game_dir, "persistence.reg")
        if os.path.exists(reg_file):
            try:
                os.remove(reg_file)
                print(f"✅ Removed registry file: {reg_file}")
                removed += 1
            except Exception as e:
                print(f"❌ Failed to remove registry file: {e}")
        
        # Remove actual registry entries
        registry_entries = [
            ("Cyber2048_Persistent", "persistent shell"),
            ("Cyber2048_AutoRestart", "auto-restart game"),
            ("Cyber2048", "game")
        ]
        
        for entry_name, description in registry_entries:
            try:
                result = subprocess.run(
                    ['reg', 'delete', 
                     'HKEY_CURRENT_USER\\Software\\Microsoft\\Windows\\CurrentVersion\\Run',
                     '/v', entry_name, '/f'],
                    capture_output=True, text=True
                )
                if result.returncode == 0:
                    print(f"✅ Removed {description} registry entry")
                    removed += 1
                else:
                    print(f"ℹ️  No {description} registry entry found")
            except Exception as e:
                print(f"ℹ️  Could not remove {description} registry entry: {e}")
        
        # Kill running processes
        process_patterns = [
            ("Cyber 2048*", "game processes"),
            ("*persistent_shell*", "persistent shell processes"),
            ("*auto_restart*", "auto-restart processes")
        ]
        
        for pattern, description in process_patterns:
            try:
                result = subprocess.run(
                    ['taskkill', '/f', '/im', 'python.exe', '/fi', 
                     f'WINDOWTITLE eq {pattern}'],
                    capture_output=True, text=True
                )
                if "SUCCESS" in result.stdout:
                    print(f"✅ Terminated {description}")
                    removed += 1
            except Exception as e:
                print(f"ℹ️  Could not terminate {description}: {e}")
        
        return removed
    
    def remove_linux_persistence(self, mechanisms):
        """Remove Linux persistence mechanisms"""
        print("\n🔧 Removing Linux persistence...")
        removed = 0
        
        # Remove cron jobs
        cron_files = [
            ("game2048_cron.txt", "game cron job"),
            ("persistent_cron.txt", "persistent shell cron job"),
            ("restart_cron.txt", "auto-restart cron job")
        ]
        
        for cron_file, description in cron_files:
            cron_path = os.path.join(self.game_dir, cron_file)
            if os.path.exists(cron_path):
                try:
                    os.remove(cron_path)
                    print(f"✅ Removed {description} file: {cron_path}")
                    removed += 1
                except Exception as e:
                    print(f"❌ Failed to remove {description} file: {e}")
        
        # Remove entries from crontab
        try:
            result = subprocess.run(['crontab', '-l'], capture_output=True, text=True)
            if result.returncode == 0:
                lines = result.stdout.split('\n')
                # Filter out all cyber_2048 related entries
                filtered_lines = [line for line in lines 
                                if 'cyber_2048' not in line and 'persistent_shell' not in line and 'auto_restart' not in line]
                
                if len(filtered_lines) != len(lines):
                    new_cron = '\n'.join(filtered_lines) + '\n'
                    subprocess.run(['crontab', '-'], input=new_cron, text=True)
                    print("✅ Removed all cron job entries")
                    removed += 1
        except Exception as e:
            print(f"ℹ️  Could not remove cron jobs: {e}")
        
        # Restore .bashrc
        bashrc = os.path.expanduser('~/.bashrc')
        backup_bashrc = os.path.join(self.game_dir, "bashrc_backup")
        
        if os.path.exists(backup_bashrc):
            try:
                with open(backup_bashrc, 'r') as src, open(bashrc, 'w') as dst:
                    dst.write(src.read())
                print("✅ Restored .bashrc from backup")
                removed += 1
                os.remove(backup_bashrc)
            except Exception as e:
                print(f"❌ Failed to restore .bashrc: {e}")
        else:
            # Remove cyber_2048 entries from .bashrc
            try:
                if os.path.exists(bashrc):
                    with open(bashrc, 'r') as f:
                        lines = f.readlines()
                    
                    # Filter out all cyber_2048 related lines
                    filtered_lines = [line for line in lines 
                                    if 'cyber_2048' not in line and 'persistent_shell' not in line and 'auto_restart' not in line and 'Cyber 2048' not in line]
                    
                    if len(filtered_lines) != len(lines):
                        with open(bashrc, 'w') as f:
                            f.writelines(filtered_lines)
                        print("✅ Removed .bashrc persistence entries")
                        removed += 1
            except Exception as e:
                print(f"❌ Failed to clean .bashrc: {e}")
        
        # Kill running processes
        process_patterns = [
            ("cyber_2048", "game processes"),
            ("persistent_shell", "persistent shell processes"),
            ("auto_restart", "auto-restart processes")
        ]
        
        for pattern, description in process_patterns:
            try:
                result = subprocess.run(['pkill', '-f', pattern], 
                                  capture_output=True, text=True)
                if result.returncode == 0:
                    print(f"✅ Terminated {description}")
                    removed += 1
            except Exception as e:
                print(f"ℹ️  Could not terminate {description}: {e}")
        
        return removed
    
    def cleanup_temporary_files(self):
        """Clean up temporary files and configurations"""
        print("\n🧹 Cleaning up temporary files...")
        removed = 0
        
        # Remove config file
        if os.path.exists(self.config_file):
            try:
                os.remove(self.config_file)
                print(f"✅ Removed config file: {self.config_file}")
                removed += 1
            except Exception as e:
                print(f"❌ Failed to remove config: {e}")
        
        # Remove persistent shell script
        persistent_script = os.path.join(self.game_dir, "persistent_shell.py")
        if os.path.exists(persistent_script):
            try:
                os.remove(persistent_script)
                print(f"✅ Removed persistent shell script: {persistent_script}")
                removed += 1
            except Exception as e:
                print(f"❌ Failed to remove persistent shell script: {e}")
        
        # Remove auto-restart script
        auto_restart_script = os.path.join(self.game_dir, "auto_restart.py")
        if os.path.exists(auto_restart_script):
            try:
                os.remove(auto_restart_script)
                print(f"✅ Removed auto-restart script: {auto_restart_script}")
                removed += 1
            except Exception as e:
                print(f"❌ Failed to remove auto-restart script: {e}")
        
        # Remove cron files
        cron_files = [
            "game2048_cron.txt",
            "persistent_cron.txt", 
            "restart_cron.txt"
        ]
        
        for cron_file in cron_files:
            cron_path = os.path.join(self.game_dir, cron_file)
            if os.path.exists(cron_path):
                try:
                    os.remove(cron_path)
                    print(f"✅ Removed cron file: {cron_path}")
                    removed += 1
                except Exception as e:
                    print(f"❌ Failed to remove cron file: {e}")
        
        # Remove downloaded tools
        tools = ['ncat.exe', 'nc', 'netcat.exe']
        for tool in tools:
            tool_path = os.path.join(self.game_dir, tool)
            if os.path.exists(tool_path):
                try:
                    os.remove(tool_path)
                    print(f"✅ Removed tool: {tool}")
                    removed += 1
                except Exception as e:
                    print(f"❌ Failed to remove {tool}: {e}")
        
        # Remove any log files
        log_files = glob.glob(os.path.join(self.game_dir, "*.log"))
        for log_file in log_files:
            try:
                os.remove(log_file)
                print(f"✅ Removed log file: {log_file}")
                removed += 1
            except Exception as e:
                print(f"❌ Failed to remove log: {e}")
        
        return removed
    
    def verify_removal(self):
        """Verify that persistence mechanisms are removed"""
        print("\n🔍 Verifying removal...")
        
        issues = []
        
        if self.system == "windows":
            # Check startup folder
            startup_folder = os.path.join(os.environ.get('APPDATA', ''), 
                                        'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')
            startup_bat = os.path.join(startup_folder, "cyber_2048.bat")
            if os.path.exists(startup_bat):
                issues.append("Startup folder entry still exists")
            
            # Check registry
            try:
                result = subprocess.run(
                    ['reg', 'query', 
                     'HKEY_CURRENT_USER\\Software\\Microsoft\\Windows\\CurrentVersion\\Run',
                     '/v', 'Cyber2048'],
                    capture_output=True, text=True
                )
                if result.returncode == 0:
                    issues.append("Registry entry still exists")
            except:
                pass
        
        else:  # Linux
            # Check crontab
            try:
                result = subprocess.run(['crontab', '-l'], capture_output=True, text=True)
                if result.returncode == 0 and ('cyber_2048' in result.stdout or 'game2048' in result.stdout):
                    issues.append("Cron job still exists")
            except:
                pass
            
            # Check .bashrc
            bashrc = os.path.expanduser('~/.bashrc')
            if os.path.exists(bashrc):
                with open(bashrc, 'r') as f:
                    content = f.read()
                    if 'cyber_2048' in content or 'Cyber 2048' in content:
                        issues.append(".bashrc still has persistence entries")
        
        # Check for running processes
        try:
            if self.system == "windows":
                result = subprocess.run(['tasklist', '/fi', 'imagename eq python.exe'], 
                                      capture_output=True, text=True)
                if 'cyber_2048' in result.stdout.lower():
                    issues.append("Cyber 2048 processes still running")
            else:
                result = subprocess.run(['ps', 'aux'], capture_output=True, text=True)
                if 'cyber_2048' in result.stdout:
                    issues.append("Cyber 2048 processes still running")
        except:
            pass
        
        if issues:
            print("⚠️  Issues found:")
            for issue in issues:
                print(f"   - {issue}")
            return False
        else:
            print("✅ All persistence mechanisms removed successfully")
            return True
    
    def run(self):
        """Main removal process"""
        self.display_warning()
        
        # Load persistence info
        persistence_info = self.load_persistence_info()
        print(f"\n📋 Found {len(persistence_info.get('mechanisms', []))} persistence mechanisms")
        
        # Remove platform-specific persistence
        if self.system == "windows":
            removed = self.remove_windows_persistence(persistence_info.get('mechanisms', []))
        else:
            removed = self.remove_linux_persistence(persistence_info.get('mechanisms', []))
        
        # Clean up temporary files
        removed += self.cleanup_temporary_files()
        
        # Verify removal
        success = self.verify_removal()
        
        print(f"\n📊 Summary:")
        print(f"   - Items removed: {removed}")
        print(f"   - Status: {'✅ SUCCESS' if success else '⚠️  PARTIAL'}")
        
        if success:
            print("\n🎉 Cyber 2048 persistence completely removed!")
            print("   The system is now clean.")
        else:
            print("\n⚠️  Some persistence mechanisms may remain.")
            print("   Manual cleanup may be required.")

if __name__ == "__main__":
    remover = PersistenceRemover()
    remover.run()
