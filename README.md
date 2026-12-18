# Border Intrusion Detection System

A computer-vision-based surveillance prototype for monitoring restricted areas, tracking detected people, assessing zone-based risk, and recording potential intrusion events.

The project uses a YOLOv8 model through Ultralytics for object detection and tracking, OpenCV for video processing, and Streamlit for a dashboard interface.

## Overview

The system processes a live camera feed and evaluates detected person activity against configured surveillance zones. It assigns a rule-based threat score using zone entry, time spent in the monitored area, and horizontal movement between frames. Higher-risk events can trigger an audible alert, save an evidence image, and append an event record to a log file.

This repository is a prototype intended for development, testing, and demonstration. It is not a certified security system and should not be used as the sole basis for real-world security decisions.

## Core Capabilities

- **Person detection and tracking:** Uses an Ultralytics YOLO model with persistent tracking IDs.
- **Zone-based monitoring:** Defines medium- and high-priority regions in the camera frame.
- **Rule-based risk scoring:** Combines zone position, time in view, and horizontal displacement into a threat score.
- **Event alerts:** Triggers a local audible alert for high and critical threat levels.
- **Evidence capture and logging:** Saves an image and records the timestamp, tracking ID, threat level, score, and zone.
- **Heatmap visualization:** Accumulates detected-person positions and displays a heatmap overlay.
- **Dashboard interface:** Provides Streamlit pages for live surveillance, analytics, threat information, heatmap analysis, logs, radar-style visualization, and diagnostics.
- **Model training script:** Includes a YOLOv8 training entry point using `data.yaml`.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Object detection and tracking | Ultralytics YOLOv8 |
| Image and video processing | OpenCV |
| Numerical processing | NumPy |
| Dashboard | Streamlit |
| Data handling | Pandas |
| Visualization | Matplotlib |

## Repository Structure

```text
border_intrusion_detection/
├── dataset/
│   └── train/
│       ├── images/
│       └── labels/
├── runs/
│   └── detect/
│       └── train3/
│           └── weights/
│               ├── best.pt
│               └── last.pt
├── main.py
├── dashboard.py
├── camera_test.py
├── train.py
├── email_alert.py
├── data.yaml
└── README.md
```

Generated output files, local virtual environments, and cache directories may vary by machine and are not required to be committed.

## Requirements

- Python 3.10 or a compatible Python version
- A working webcam for live camera testing
- Windows is required for the `winsound`-based audio alert in `main.py`

Install the Python dependencies:

```bash
pip install ultralytics opencv-python numpy streamlit pandas matplotlib
```

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/JanviTomar251/border_intrusion_detection.git
   cd border_intrusion_detection
   ```

2. Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install the dependencies using the command in the Requirements section.

4. Confirm that the trained model exists at:

   ```text
   runs/detect/train3/weights/best.pt
   ```

   If the model file is not present, train a model using the instructions below.

## Running the Application

### Live detection and tracking

```bash
python main.py
```

The script opens the default camera (`0`), runs person detection and tracking, displays the configured monitoring zones and heatmap, and writes event snapshots and records when its alert conditions are met. Press `Esc` to exit.

### Dashboard

```bash
streamlit run dashboard.py
```

Open the local URL printed by Streamlit in your browser.

### Camera test

```bash
python camera_test.py
```

Use this script to check camera access before running the main application.

## Model Training

The training script loads the pretrained YOLOv8 nano model and trains it using the dataset configuration in `data.yaml`.

```bash
python train.py
```

The current training script is configured for 3 epochs. Update the epoch count and dataset configuration in `train.py` and `data.yaml` as appropriate for your experiment.

The main detection script currently loads:

```text
runs/detect/train3/weights/best.pt
```

If your training run produces weights in a different directory, update the model path in `main.py` accordingly.

## Threat Assessment Logic

The live detection script uses a rule-based score:

| Signal | Scoring behaviour |
|---|---|
| Person detected in high-priority zone | Adds 4 points |
| Person detected in medium-priority zone | Adds 2 points |
| Tracked person remains in view beyond the configured frame threshold | Adds 2 points |
| Horizontal displacement exceeds the configured threshold | Adds 3 points |

The resulting score is mapped to LOW, MEDIUM, HIGH, or CRITICAL categories. The thresholds and zone coordinates are defined in `main.py` and should be calibrated for the camera position, frame dimensions, and intended test environment.

These values are heuristic rules, not a statistically calibrated probability of threat.

## Output and Event Records

When a high or critical event is raised, the main script:

1. Prints an alert with the tracking ID and threat category.
2. Plays a local beep.
3. Saves a timestamped image in the current working directory.
4. Appends an entry to `log.txt`.

The log entry contains the timestamp, tracking ID, threat category, score, and zone.

## Configuration

Review these settings before running the application:

- `HIGH_ZONE` and `MEDIUM_ZONE` in `main.py` define the monitored regions.
- The camera index in `cv2.VideoCapture(0)` selects the input camera.
- The model path in `main.py` identifies the trained weights.
- The thresholds in the threat-scoring section control when risk levels are assigned.
- `data.yaml` defines the dataset paths and class names used for training.

## Email Alert Configuration

The repository includes `email_alert.py` for sending an email with an image attachment. Before using it, configure sender credentials securely through environment variables or a secrets manager.

Do not hardcode email passwords, app passwords, API keys, or other credentials in source code. If a credential has ever been committed to a public repository, revoke or rotate it immediately.

## Limitations

- Detection quality depends on the training data, camera quality, lighting, viewpoint, and model configuration.
- The current risk score is heuristic and should not be interpreted as a validated threat probability.
- Zone coordinates are fixed in the source code and require manual calibration.
- The live camera and dashboard components are prototypes; some dashboard analytics and visualizations may use demonstration data rather than live model outputs.
- The `winsound` alert is Windows-specific.
- The system requires human review. A detection or alert may be incorrect and must not be treated as confirmation of an intrusion.

## Responsible Use

Use this project only in authorized environments. Follow applicable privacy, data-protection, and surveillance laws. Restrict access to captured images and logs, and obtain appropriate authorization before monitoring people or premises.

## License

No license has been specified for this repository. Unless a license is added, reuse and redistribution are not automatically granted.
