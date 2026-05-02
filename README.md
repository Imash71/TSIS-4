# 🐍 TSIS2 — Snake Game
## 📌 Description
This project is a Snake game made with Python and Pygame.  
It includes menu, settings, scoring system and simple gameplay mechanics.
---
## 🎮 Features
- Snake movement with arrow keys
- Food system (snake grows)
- Score system
- Game over on collision
- Main menu (Play / Settings)
- Settings system (saved in JSON)
- Grid ON/OFF option
- Sound ON/OFF option
---
## 🎮 Controls
### Menu
- SPACE → Start game
- S → Open settings
### Game
- ↑ ↓ ← → → Move snake
- R → Restart after game over
### Settings
- G → Toggle grid
- O → Toggle sound
- M → Back to menu
---
## 📁 Project Structure
TSIS2/
├── main.py
├── settings.json
└── assets/ (optional sounds)
---
## ⚙️ Requirements
pip install pygame
---
## ▶️ Run
python main.py
---
## 💾 Settings (JSON)
{
 "sound": true,
 "grid": true
}
---
## 🏆 Goal
Eat food, grow snake, and get highest score without dying.
---
## 👨‍💻 Author
Student project (TSIS2)
Made with Python + Pygame
