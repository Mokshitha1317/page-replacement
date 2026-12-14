# Page Replacement and Disk Scheduling Simulator

A beginner-friendly full-stack Operating Systems mini project built with Python Flask, HTML, CSS and JavaScript.

## Features
- Page replacement: FIFO, LRU and Optimal
- Disk scheduling: FCFS, SSTF, SCAN and C-SCAN
- Step-by-step page frame table
- Page hits, page faults and hit ratio
- Disk request order, total head movement and average movement
- Input validation and responsive dashboard

## Requirements
- Python 3.9 or newer
- VS Code (recommended)
- Chrome, Edge or another modern browser

## Run on Windows
1. Extract the ZIP file.
2. Open the extracted folder in VS Code.
3. Open Terminal in VS Code.
4. (Optional but recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
6. Start the application:
   ```bash
   python app.py
   ```
7. Open this address in your browser:
   `http://127.0.0.1:5000`

## Run on macOS / Linux
Use `source venv/bin/activate` to activate the environment, then follow steps 5–7.

## Suggested demo inputs
**Page replacement**
- Page sequence: `1, 2, 3, 1, 4, 5`
- Frames: `3`
- Try FIFO, LRU and OPTIMAL.

**Disk scheduling**
- Queue: `98, 183, 37, 122, 14, 124, 65, 67`
- Initial head: `53`
- Maximum cylinder: `199`
- Try FCFS, SSTF, SCAN and C-SCAN.

## Project structure
```text
Page_Replacement_Disk_Scheduling/
├── app.py
├── page_replacement.py
├── disk_scheduling.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Learning note
- A page hit occurs when the requested page is already in a frame.
- A page fault occurs when the requested page is not in memory.
- Disk head movement is the sum of absolute differences between consecutive head positions.
- SCAN and C-SCAN include movement to the disk end (or start) when needed for the sweep.
