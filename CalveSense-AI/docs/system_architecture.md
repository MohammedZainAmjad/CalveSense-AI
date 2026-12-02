# CalveSense system architecture

```mermaid
flowchart TD
 A[Pregnant cow] --> B[Wearable tail unit]
 B --> C[MPU6050 accelerometer + gyroscope]
 C --> D[ESP32 edge processor]
 D --> E[Timestamped motion data]
 E --> F[Signal filtering and feature extraction]
 F --> G[Behaviour classification model]
 H[Breeding records / expected calving date] --> G
 G --> I{Potential calving pattern?}
 I -- No --> J[Continue monitoring and local logging]
 J --> E
 I -- Yes --> K[Confidence and persistence checks]
 K --> L[Potential calving alert]
 L --> M[GSM / SMS]
 L --> N[Farmer dashboard]
 N --> O[Farmer checks cow / contacts veterinarian]
 O --> P[Outcome and observation record]
 P --> Q[Dataset review and model improvement]
```

## Data flow
1. MPU6050 samples movement.
2. ESP32 timestamps and emits/stores sensor readings.
3. Preprocessing filters noise and extracts window-level features.
4. A model evaluates patterns against labelled training data.
5. Expected calving date provides context, not proof of labour.
6. A confidence/persistence layer decides whether to create a potential alert.
7. SMS/dashboard notifies the farmer.
8. Farmer/veterinary observations are recorded for evaluation.

## Design principles
Local-first sensing; no continuous cloud dependency for primary detection; explicit distinction between potential alert and diagnosis; consent and secure data handling; modular expansion.
