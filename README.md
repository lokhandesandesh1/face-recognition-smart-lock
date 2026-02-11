# Face Recognition Smart Lock

A hybrid AI + Embedded security system that uses real-time face recognition to control a physical locking mechanism via Arduino.

---

## System Architecture

Webcam → Python (Face Recognition) → Serial Communication → Arduino → Servo Lock

---

## Features

- Face registration GUI
- Real-time face recognition
- Serial communication with Arduino
- Automated lock/unlock mechanism
- Visual feedback with bounding boxes
- Access logging

---

## Folder Structure

```text
 face-recognition-smart-lock/
├── arduino/
│ └── smart_lock.ino
├── python/
│ ├── recognize.py
│ └── faceui.py
├── database/
│ └── README.txt
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE
```


---

## How to Run

1. Upload `smart_lock.ino` to Arduino.
2. Close Arduino Serial Monitor.
3. Install dependencies:

   pip install -r requirements.txt

4. Register faces:

   python python/faceui.py

5. Run recognition system:

   python python/recognize.py

---

## Notes

- The database folder stores captured images locally.
- Face images are excluded from this repository for privacy.
- Performance may vary depending on CPU capabilities.

---

## Future Improvements

- Improve face matching accuracy
- Add multi-factor authentication
- Implement Raspberry Pi standalone version
- Add database encryption
