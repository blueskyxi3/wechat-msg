import argparse
import subprocess
from time import sleep
import pyperclip
import pyperclipimg
import pyautogui

# Delay between pyautogui actions (seconds)
pyautogui.PAUSE = 0.05


def open_wechat() -> None:
    """Open WeChat directly on macOS."""
    subprocess.run(['open', '-a', 'WeChat'], check=False)
    sleep(2)


def search_friend(name: str) -> None:
    """
    Search for a contact by name.

    Requires WeChat to be already open and in main window.
    Opens search box, types the contact name, and presses enter to open chat.
    """
    print(f"[DEBUG] Starting search for contact: {name}")
    
    # Ensure we're not in any input field
    pyautogui.press('escape')
    sleep(0.5)
    
    # Open search with Cmd+F
    pyautogui.hotkey('command', 'f')
    sleep(1.0)
    print("[DEBUG] Search dialog opened with Cmd+F")
    
    # Clear any existing text in search box
    pyautogui.hotkey('command', 'a')
    sleep(0.2)
    
    # Type the contact name
    pyperclip.copy(name)
    pyautogui.hotkey('command', 'v')
    sleep(1.5)
    print(f"[DEBUG] Typed contact name: {name}")
    
    # Press enter to open the chat with the first search result
    pyautogui.press('enter')
    sleep(1.5)
    print(f"[DEBUG] Opened chat window for contact")



def send_message(message: str) -> None:
    """
    Send a text message.

    Requires the chat window to be already open (use search_friend first).
    Pastes message into input box and sends.
    """
    print(f"[DEBUG] Preparing to send message: {message}")
    
    # Ensure focus is on the message input area by pressing Tab
    pyautogui.press('tab')
    sleep(0.3)
    print("[DEBUG] Focused on message input area")
    
    # Copy and paste the message
    pyperclip.copy(message)
    pyautogui.hotkey('command', 'v')
    sleep(0.8)
    print(f"[DEBUG] Pasted message into input box")
    
    # Send the message
    pyautogui.press('enter')
    sleep(1.0)
    print(f"[DEBUG] Message sent")


def send_image(image_path: str) -> None:
    """
    Send an image file.

    Requires the chat window to be already open (use search_friend first).
    Copies image to clipboard, pastes, and sends.
    """
    # Copy image content to clipboard
    pyperclipimg.copy(image_path)
    pyautogui.hotkey('command', 'v')
    sleep(0.5)
    pyautogui.press('enter')


def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description="Send messages and images via WeChat"
    )
    parser.add_argument(
        '--name',
        type=str,
        required=True,
        help="Contact or group name"
    )
    parser.add_argument(
        '--message',
        type=str,
        required=False,
        help="Text message to send"
    )
    parser.add_argument(
        '--image_path',
        type=str,
        required=False,
        help="Path to image file"
    )
    arguments = vars(parser.parse_args())

    # Validate: at least one of message or image_path must be provided
    if not arguments.get('message') and not arguments.get('image_path'):
        parser.error("At least one of --message or --image_path is required")

    # Step 1: Open WeChat
    open_wechat()
    sleep(1)
    print("WeChat opened successfully.")
    # Step 2: Search for the contact
    search_friend(arguments['name'])
    sleep(1)
    print(f"Contact '{arguments['name']}' selected successfully.")
    # Step 3: Send message (if provided)
    if arguments.get('message'):
        send_message(arguments['message'])
        sleep(1)
    print("Message sent successfully.")
    # Step 4: Send image (if provided)
    if arguments.get('image_path'):
        send_image(arguments['image_path'])
        sleep(1)
        print("Image sent successfully.")


if __name__ == "__main__":
    main()