# Handwritten Math Equation Calculator (YOLOv10 + Whiteboard)

An interactive Python application that reads handwritten mathematical equations drawn by the user on a whiteboard, detects each digit and operator using a custom-trained **YOLOv10** model, parses the detected symbols into a valid mathematical expression, and computes the solution.

<p align="center">
  <img src="./demo_whiteboard.png" alt="Whiteboard Sketchpad Live Snapshot" width="460" />
</p>

## How It Works
1. **Model Training:** Trained a **YOLOv10x** (`ultralytics`) object detection model on handwritten digits and mathematical operator datasets (including Hugging Face handwritten digits and math equation datasets) for 50 epochs (`imgsz=240`, `batch=16`).
2. **Interactive Whiteboard (`WhiteBoard.py`):** Built a Python `Tkinter` sketchpad where the user draws an equation with mouse input, switches pen color or eraser, and submits the canvas as an image.
3. **Equation Parsing & Evaluation:** Runs the trained detector on the submitted board image, sorts detected digits and operators left-to-right, builds the equation string, and evaluates the final result.

## Project Structure
```text
handWrittingCalculator/
├── WhiteBoard.py                                      # Interactive Tkinter whiteboard sketchpad
├── demo_whiteboard.png                                # Live run snapshot
├── YOLOv10/
│   ├── math_equation_solver_train_YOLOv10.ipynb       # YOLOv10x training notebook
│   └── runs.txt                                       # Link to trained model weights & training runs
└── README.md
```

## Quick Start
```bash
pip install pillow ultralytics
python WhiteBoard.py
```

Draw any math equation on the whiteboard and click **Submit** to save the sketch for inference.
