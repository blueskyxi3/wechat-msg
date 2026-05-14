---
name: wechat-msg
description: macOS WeChat automation - sending messages and images via pyautogui keyboard simulation.
---

# WeChat

macOS WeChat automation - sending messages and images via pyautogui keyboard simulation.

## Features

- Open WeChat 
- Search for contacts/groups
- Send text messages
- Send images

## Requirements

- macOS system
- Python 3.x (miniconda preferred)
- WeChat desktop app

## Dependencies

```bash
pip install pyautogui pyperclip pyperclipimg
```

## Usage

```bash

python scripts/wechat_send.py --name "Contact Name" --message "Message content"
python scripts/wechat_send.py --name "Contact Name" --image_path="/path/to/image.png"
python scripts/wechat_send.py --name "Contact Name" --message "Check this out" --image_path="test.png"
```

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--name` | Yes | Contact or group name |
| `--message` | At least one | Text message to send |
| `--image_path` | At least one | Path to image file |

## How It Works

1. **Open WeChat**: open "微信" 
2. **Search contact**: Simulate Cmd+F to open search, paste contact name, press Enter
3. **Send message**: Copy text to clipboard, paste and send
4. **Send image**: Copy image to clipboard, paste and send

## Important Notes

- **Accessibility permission** is required for terminal/IDE
- WeChat must be logged in
- Contact name must match exactly as shown in WeChat
- Do not operate mouse/keyboard during sending to avoid interference

## File Structure

```
wechat-skill/
├── SKILL.md
├── scripts/
│   └── wechat_send.py
```
