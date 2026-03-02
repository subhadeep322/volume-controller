📺 Hand Gesture TV Remote (Volume Control)
Control your TV's volume using just your webcam and hand gestures! This project uses computer vision (OpenCV & MediaPipe) on your PC to detect specific hand gestures and triggers your TV via an Android phone using MacroDroid and Zaza Remote.
✨ Features
👍 Volume UP: Triggered by a "Thumbs Up" gesture.
🤏 Volume DOWN: Triggered by a "Pinch" gesture (Thumb and Index finger).
⚡ Zero Lag: Uses threading to send network requests in the background so your camera feed stays smooth.
⏱️ Cooldown System: Prevents rapid-fire volume changes.
🛠️ Prerequisites
Hardware:
A PC/Laptop with a webcam.
An Android smartphone (with an IR Blaster or connected to a smart TV).
Software/Apps:
Python 3.x installed on your PC.
Zaza Remote installed on your Android phone.
MacroDroid installed on your Android phone.
🚀 Setup Guide
Follow these steps exactly to link your PC gestures to your physical TV.
Step 1: Set up Zaza Remote
Download and open Zaza Remote on your phone.
Pair the app with your TV (usually via IR blaster or Wi-Fi).
Ensure the physical on-screen buttons in Zaza Remote (Volume Up / Volume Down) successfully control your TV.
Step 2: Set up MacroDroid
You need to create two macros in MacroDroid (one for Volume Up, one for Volume Down).
Open MacroDroid and click Add Macro.
Set the Trigger: Go to Connectivity -> Webhook (URL).
Name your identifier (e.g., vol_up).
MacroDroid will generate a unique URL for you. Save this URL.
Set the Action: Go to Applications -> Tasker/Locale Plugin -> select Zaza Remote.
Configure the plugin to press the TV's Volume Up button.
Save the Macro.
Repeat this process to create a second macro for Volume Down and get your second Webhook URL.
Step 3: Configure the Python Script
Clone or download this repository.
Open the Python script in your favorite code editor.
Paste the URLs you got from MacroDroid into the script:
code
Python
URL_UP = "https://trigger.macrodroid.com/YOUR_DEVICE_ID/vol_up" 
URL_DOWN = "https://trigger.macrodroid.com/YOUR_DEVICE_ID/vol_down"
Step 4: Install Dependencies & Run
Open your terminal/command prompt and install the required Python libraries:
code
Bash
pip install opencv-python mediapipe requests
Run the script:
code
Bash
python gesture_remote.py
🧠 How the Code Works
This script uses Google's MediaPipe to map 21 3D landmarks on your hand in real-time.
The Pinch Gesture (Volume Down):
The script calculates the distance between the tip of your thumb (Landmark 4) and the tip of your index finger (Landmark 8).
It divides this by your palm size to create a "ratio." This ensures the pinch works whether your hand is close to the camera or far away.
If the ratio drops below 0.3, it registers as a Pinch.
The Thumbs Up Gesture (Volume Up):
The script checks the Y-coordinates (height) of your fingers.
It verifies that the Thumb Tip is pointing up (higher than the thumb joint).
It then verifies that the Index, Middle, and Pinky fingers are "folded" (their tips are lower than their knuckles).
Webhooks & Threading:
When a gesture is detected, the script uses the requests library to "ping" the MacroDroid URL.
To prevent the video feed from freezing while waiting for the network request to finish, the script uses threading.Thread to send the request in the background.
🎮 Controls
Show a Thumbs Up to the camera to increase volume.
Pinch your thumb and index finger together to decrease volume.
Press the q key on your keyboard to quit the application.
