# Hand Gesture Recognition

A webcam-based Python application that recognizes a small set of hand gestures using MediaPipe and performs mouse, scroll, and keyboard actions through PyAutoGUI. OpenCV provides the live camera view and displays the detected gesture on screen.

## Features

- On-screen hand landmark visualization
- Mouse cursor control with the index finger
- Left mouse click with a pinch gesture
- Page scrolling with index and middle fingers
- Refresh shortcut (`Ctrl+R`) with three raised fingers
- Application switching shortcut (`Alt+Tab`) with thumb and pinky raised
- Mirrored camera view
- Gesture status panel

## Requirements

- Windows
- Python 3.8 or later
- A webcam
- Internet access for the first MediaPipe setup, if required

The application uses:

- OpenCV
- MediaPipe
- PyAutoGUI

## Installation

Clone or download this project, open a terminal in the project directory, and create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install --upgrade pip
pip install opencv-python mediapipe pyautogui
```

If PowerShell blocks virtual environment activation, run this command once in the current PowerShell session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Usage

Run the application:

```powershell
python GestureRecogination.py
```

Keep one hand visible to the webcam and allow a moment for MediaPipe to detect and track it.

Press `Esc` to close the application.

## Gesture Guide

| Hand gesture | Action |
|---|---|
| Index finger raised | Move the mouse cursor |
| Thumb and index finger pinched, with no fingers raised | Left-click |
| Index and middle fingers raised | Scroll up or down |
| Index, middle, and ring fingers raised | Send `Ctrl+R` to refresh |
| Thumb and pinky raised | Send `Alt+Tab` to switch applications |

The application waits one second between keyboard and click actions to reduce accidental repeated input.

## Important Notes

- Run the script in a stable, well-lit environment.
- The virtual camera is mirrored so the cursor may feel more natural to control.
- PyAutoGUI controls the active desktop, so keep the target window visible before running gesture actions.
- Close the webcam window with `Esc` rather than only closing the Python process.
- Gesture recognition is limited to one hand.

## Troubleshooting

### Camera cannot be opened

- Check that another application is not exclusively using the webcam.
- Confirm that Windows camera permissions allow Python or your terminal to access the camera.
- If the intended camera is not camera index `0`, update `cv2.VideoCapture(0)` in `GestureRecogination.py`.

### The hand is not detected

- Improve lighting and move the hand farther from or closer to the camera.
- Keep the palm and fingers clearly visible.
- Avoid busy backgrounds and excessive motion.

### `mediapipe` cannot be imported

Use a supported Python 64-bit version and reinstall MediaPipe:

```powershell
python -m pip install --upgrade mediapipe
```

## Project Structure

```text
handpro/
|-- GestureRecogination.py
`-- README.md
```
