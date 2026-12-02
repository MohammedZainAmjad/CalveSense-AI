# CalveSense AI
### AI-assisted smart calving detection and livestock monitoring

CalveSense is a proposed low-cost wearable and software platform for monitoring cattle tail movement and notifying farmers when patterns potentially associated with approaching calving are detected.

**Current status:** Early prototype scaffold. Firmware and software are starting points for engineering development. No calving-detection model has been field validated, and no performance claim is made.

## Objectives
- Capture tail movement using an MPU6050 accelerometer/gyroscope and ESP32.
- Build a labelled dataset of normal, pre-calving and labour-associated observations with veterinary guidance.
- Develop and evaluate movement-pattern classification models.
- Provide local-first monitoring and farmer alerts.
- Design for small dairy farms, low connectivity and animal comfort.

## Repository structure
```text
CalveSense-AI/
├── hardware/esp32_sensor.ino
├── data/README.md
├── model/
│   ├── preprocessing.py
│   ├── train_model.py
│   └── predict.py
├── dashboard/app.py
├── communication/sms_alert.py
├── docs/
│   ├── system_architecture.md
│   ├── hardware_design.md
│   ├── dashboard_specification.md
│   ├── data_collection_protocol.md
│   └── validation_plan.md
├── assets/
│   ├── system_architecture.png
│   ├── hardware_concept.png
│   └── dashboard_concept.png
└── requirements.txt
```

## Quick start
```bash
git clone https://github.com/YOUR-USERNAME/CalveSense-AI.git
cd CalveSense-AI
python -m venv .venv
```
Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```
macOS/Linux:
```bash
source .venv/bin/activate
pip install -r requirements.txt
streamlit run dashboard/app.py
```
The dashboard uses illustrative demo records. It is not connected to a real cow or trained prediction model.

## Hardware bench test
Open `hardware/esp32_sensor.ino` in Arduino IDE. Install Adafruit MPU6050 and Adafruit Unified Sensor libraries. Select the correct ESP32 board and port. Check `docs/hardware_design.md` before powering the circuit.

## Sensor CSV format
Firmware emits:
`timestamp_ms,ax_g,ay_g,az_g,gx_dps,gy_dps,gz_dps`

For model development, create a separate labelled dataset with `cow_id`, timestamp, sensor readings and veterinarian/researcher-assigned labels. See `data/README.md`. Do not train on synthetic dashboard data.

## Scientific and animal-welfare limitations
- Tail movement is not uniquely caused by labour. Fly-swatting, irritation, normal movement, handling and device fit can create similar signals.
- The system is an experimental decision-support/early-warning aid, not a veterinary diagnostic device.
- It must not replace observation, veterinary assessment or emergency care.
- Do not attach an untested prototype to an animal. Obtain farmer consent, veterinary review and any required animal ethics approvals before supervised trials.
- Do not claim a specific warning time or accuracy until measured in prospective field trials.

## Development milestones
1. Bench-test sensor acquisition and timestamped CSV logging.
2. Validate mounting comfort and data quality under veterinary supervision.
3. Collect consented, labelled cattle data.
4. Establish a baseline detector and compare ML models.
5. Conduct cow-wise held-out evaluation and prospective validation.
6. Add SMS and dashboard integration.
7. Pilot with farmers and veterinarians.
