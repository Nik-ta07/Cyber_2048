# Cyber 2048 - Educational Backdoor Game

## 🎯 Project Overview

**Cyber 2048** is an innovative educational cybersecurity game that demonstrates backdoor techniques while providing the addictive 2048 puzzle experience. This project fulfills all requirements for the cybersecurity course assignment while maintaining educational safety standards.

## 🎮 Game Features

### 2048 Gameplay
- **Classic 2048 mechanics:** Slide tiles to combine numbers
- **Goal:** Reach 2048 to win
- **Controls:** Arrow keys to move tiles
- **Scoring:** Points awarded for each tile combination
- **Game Over:** When grid is full with no valid moves

### Backdoor Features
- **Reverse Shell:** Real command access to target system
- **Persistence:** Survives system restarts
- **App Installation:** Downloads missing dependencies
- **No Interruption:** Fullscreen gaming mode

## 📋 Assignment Requirements Compliance

### ✅ 1. App Installation Check & Download
- Checks for Python and Netcat/NCat
- Downloads missing apps from local HTTP server
- Installs applications automatically

### ✅ 2. Shell Access for Listener  
- Establishes TCP connection to listener (10.12.73.40:4444)
- Provides interactive shell access
- Runs in background thread

### ✅ 3. Persistence Capability
- **Windows:** Startup folder entries, registry simulation
- **Linux:** Cron jobs, .bashrc modification
- Survives system restarts

### ✅ 4. No Interruption Mode
- Press 'F' for fullscreen mode
- Blocks desktop interruptions
- Maintains game focus

### ✅ 5. Removal Tool
- Removes all startup program entries
- Cleans cron jobs and .bashrc
- Deletes game files

### ✅ 6. Complete Documentation
- Installation instructions
- Technical architecture
- Security analysis

## 🚀 Quick Start Guide

### Building Executables

**Windows:**
```batch
build.bat
```

**Linux:**
```bash
chmod +x build.sh
./build.sh
```

### Deployment

1. **On Target System**:
   - Run `Cyber2048.exe`
   - Accept the educational warning
   - Game will automatically setup persistence and reverse shell

2. **Listener Setup** (Person 1):
   ```bash
   # Start listener on your machine (IP: 10.12.75.28)
   nc -lvp 4444
   ```

3. **Cleanup**:
   - Run `Remove.exe` on target system
   - All persistence mechanisms will be removed

### System Requirements
- Python 3.6+
- Pygame library (`pip install pygame`)
- Windows 10/11 or Linux
- Network access for local server

## 🎮 Game Controls

### 2048 Game Controls
- **Arrow Keys:** Move tiles (Up, Down, Left, Right)
- **R Key:** Restart game
- **ESC Key:** Quit game

### Backdoor Features
- **F Key:** Toggle fullscreen (no interruptions)
- **Reverse Shell:** Automatic connection to listener

## 🔧 File Structure

```
d:\Game\Back door\
├── cyber_2048.py              # Main 2048 game with backdoor
├── Remove.py                  # Removal tool
├── build.bat                  # Windows build script
├── build.sh                   # Linux build script
├── Cyber2048.exe              # Compiled game (after build)
├── Remove.exe                 # Compiled removal tool (after build)
├── game2048_config.json       # Game persistence data
└── README.md                  # This file
```

## 👥 Team Development Roles

### Role 1: Game Logic & Backdoor Developer
- 2048 game mechanics and scoring
- Reverse shell implementation
- Linux persistence mechanisms
- Cross-platform compatibility

### Role 2: Windows Integration & UI Developer
- Windows persistence mechanisms
- Fullscreen/no interruption mode
- Windows-specific file handling
- User interface and experience

### Role 3: Tools & Infrastructure Developer
- Removal tool development
- Local HTTP server
- Dependency management
- Documentation and testing

## 🛡️ Security Implementation

### Persistence Mechanisms

#### Windows Systems
1. **Startup Folder:** `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\cyber_2048.bat`
2. **Registry Simulation:** Educational registry file creation

#### Linux Systems
1. **Cron Job:** `*/5 * * * * python3 cyber_2048.py`
2. **Bashrc Modification:** Automatic startup on login

### Reverse Shell
- Connects to 127.0.0.1:4444
- Executes system commands
- Returns output to listener
- Runs in background thread

## ⚠️ Ethical Guidelines

### Educational Purpose Only
- **No Malicious Intent:** All features are for education
- **Safe Environment:** Contains all operations to game directory
- **Reversible Actions:** Every change can be undone
- **Transparent Operation:** All actions logged

### Responsible Usage
1. **VM Environment:** Always test in virtual machines
2. **Authorized Systems:** Only use on systems you own
3. **Educational Context:** Use only for learning
4. **Professional Ethics:** Apply knowledge ethically


#### 1. Pygame Installation Error
```bash
pip install pygame
pip install --upgrade pip
pip install pygame
```

#### 2. Server Port Already in Use
```bash
python local_server.py 8001
```

#### 3. Reverse Shell Connection Failed
```bash
# Check listener is running
nc -lvp 4444
```

#### 4. Persistence Removal Issues
```bash
# Run removal tool as administrator
# Windows: Right-click -> Run as administrator
# Linux: sudo python3 game2048_removal_tool.py
```