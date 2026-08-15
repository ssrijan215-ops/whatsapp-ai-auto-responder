import time
import webbrowser
import os

import pyautogui
import pyperclip
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from .env
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found. Add it to your .env file.")

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

# Open WhatsApp Web
webbrowser.open("https://web.whatsapp.com")
print("Waiting for WhatsApp Web...")
time.sleep(15)

# NOTE: These pixel coordinates are screen-resolution specific.
# Recalibrate them for your own screen/browser window before running.

# Click on the chat you want to open
pyautogui.click(267, 428)

# Wait for the chat to open
time.sleep(2)

# Move to the beginning of the conversation
pyautogui.moveTo(582, 534, duration=0.3)

# Hold the mouse button
pyautogui.mouseDown(button="left")

# Drag till the end of the chat
pyautogui.moveTo(755, 1011, duration=2)

# Release the mouse button
pyautogui.mouseUp(button="left")
time.sleep(0.5)

# Copy the selected conversation
pyautogui.hotkey("ctrl", "c")
time.sleep(1)

# Get copied conversation
selected_text = pyperclip.paste()
print("========== Conversation ==========")
print(selected_text)
print("==================================")

# If nothing was copied, stop the program
if selected_text.strip() == "":
    print("No conversation copied.")
    exit()

# Generate AI reply
try:
    chat_completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """
You are chatting on WhatsApp.
Reply ONLY to the LAST message.
Rules:
- Reply naturally.
- Keep the reply under 25 words.
- Do not explain anything.
- Output only the reply.
"""
            },
            {
                "role": "user",
                "content": selected_text
            }
        ],
        temperature=0.7,
        max_tokens=60
    )
    reply = chat_completion.choices[0].message.content.strip()
except Exception as e:
    print(f"Error generating AI reply: {e}")
    exit()

print("\n========== AI Reply ==========")
print(reply)
print("==============================")

# If AI gives no reply, stop the program
if reply.strip() == "":
    print("AI did not generate any reply.")
    exit()

# Copy AI reply
pyperclip.copy(reply)

# Paste the reply
pyautogui.hotkey("ctrl", "v")

# Press Enter to send
pyautogui.press("enter")

print("Message Sent Successfully!")
