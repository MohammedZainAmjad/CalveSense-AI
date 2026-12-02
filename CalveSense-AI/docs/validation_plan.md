# Validation plan

1. Bench validation: verify axes, units, sampling interval, timestamp continuity and data export.
2. Non-animal fixture testing: test motion response and enclosure durability.
3. Supervised fit assessment: veterinary review and animal comfort monitoring before extended use.
4. Observational data collection: obtain labelled normal and pre-calving records with consent and approvals.
5. Model development: compare rule-based baseline and candidate classifiers.
6. Evaluation: hold out entire cows where feasible; report sensitivity, specificity, precision, recall, false alerts per cow-day, missed events and warning-time distribution.
7. Prospective pilot: freeze the model before testing on new animals and report confidence intervals.

Avoid data leakage: do not randomly split sensor rows from the same cow across training and test sets. Set numerical go/no-go thresholds with veterinary and farmer stakeholders before the pilot.
