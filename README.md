***

```python
readme_content = """# 📺 Hand Gesture TV Remote (Volume Control)

Control your TV's volume using just your webcam and hand gestures! This project uses computer vision (OpenCV & MediaPipe) on your PC to detect specific hand gestures and triggers your TV via an Android phone using **MacroDroid** and **Zaza Remote**.

### ✨ Features
* **👍 Volume UP:** Triggered by a "Thumbs Up" gesture.
* **🤏 Volume DOWN:** Triggered by a "Pinch" gesture (Thumb and Index finger).
* **⚡ Zero Lag:** Uses threading to send network requests in the background so your camera feed stays smooth.
* **⏱️ Cooldown System:** Prevents rapid-fire volume changes.

---

## 🛠️ Prerequisites

**Hardware:**
* A PC/Laptop with a webcam.
* An Android smartphone (with an IR Blaster or connected to a smart TV).

**Software/Apps:**
* Python 3.x installed on your PC.
* [Zaza Remote](https://play.google.com/store/apps/details?id=com.tiqiaa.remote) installed on your Android phone.
* [MacroDroid](https://play.google.com/store/apps/details?id=com.arlosoft.macrodroid) installed on your Android phone.

---

## 🚀 Setup Guide

Follow these steps exactly to link your PC gestures to your physical TV.

### Step 1: Set up Zaza Remote
1. Download and open **Zaza Remote** on your phone.
2. Pair the app with your TV (usually via IR blaster or Wi-Fi).
3. Ensure the physical on-screen buttons in Zaza Remote (Volume Up / Volume Down) successfully control your TV.

### Step 2: Set up MacroDroid
You need to create **two** macros in MacroDroid (one for Volume Up, one for Volume Down).
1. Open **MacroDroid** and click **Add Macro**.
2. **Set the Trigger:** Go to `Connectivity` -> `Webhook (URL)`. 
   * Name your identifier (e.g., `vol_up`). 
   * MacroDroid will generate a unique URL for you. **Save this URL.**
3. **Set the Action:** Go to `Applications` -> `Tasker/Locale Plugin` -> select **Zaza Remote**.
   * Configure the plugin to press the TV's **Volume Up** button.
4. Save the Macro.
5. **Repeat** this process to create a second macro for **Volume Down** and get your second Webhook URL.

### Step 3: Configure the Python Script
1. Open your Python script.
2. Paste the URLs you got from MacroDroid into the variables at the top:
   `URL_UP = "https://trigger.macrodroid.com/YOUR_DEVICE_ID/vol_up"`
   `URL_DOWN = "https://trigger.macrodroid.com/YOUR_DEVICE_ID/vol_down"`

### Step 4: Install Dependencies & Run
Open your terminal/command prompt and install the required Python libraries:
`pip install opencv-python mediapipe requests`

Run the script:
`python gesture_remote.py`

---

## 🎮 Controls
* Show a **Thumbs Up** to the camera to increase volume.
* **Pinch** your thumb and index finger together to decrease volume.
* Press the **`q`** key on your keyboard to quit the application.
"""

# Create the file
with open("README.md", "w", encoding="utf-8") as file:
    file.write(readme_content)

print("✅ README.md file has been successfully created in your current folder!")
