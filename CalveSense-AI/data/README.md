# Data management and schema

## Raw firmware stream
`timestamp_ms,ax_g,ay_g,az_g,gx_dps,gy_dps,gz_dps`

## Proposed labelled research dataset
- `cow_id`: anonymised animal identifier
- `timestamp`: ISO-8601 timestamp
- `ax_g`, `ay_g`, `az_g`: acceleration in g
- `gx_dps`, `gy_dps`, `gz_dps`: angular velocity in degrees/second
- `label`: veterinarian/research protocol-defined label
- `event_time`: actual observed calving time, if applicable
- `expected_calving_date`: recorded estimate, if available
- `days_to_expected_calving`: derived contextual feature

Agree labels and observation windows with a veterinarian before collection. Sensor movement alone must not be used to decide that labour occurred. Preserve raw data and track cleaning steps.

Obtain farmer consent and required approvals. Avoid storing personally identifying farmer details in research exports. Restrict access to raw data. Never train on synthetic dashboard data.
