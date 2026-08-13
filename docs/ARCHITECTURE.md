# Architecture

## Overview

The ambulance digital twin is organized as a simple pipeline that separates simulated inputs, the virtual state model, rules, visualization, and future 3D simulation.

```mermaid
flowchart TD
    A[Synthetic Ambulance Simulator]
    B[Vehicle Telemetry]
    C[Equipment Status]
    D[Environmental State]
    E[Digital Twin State Model]
    F[Operational Rule Engine]
    G[Historical Event Log]
    H[Dashboard]
    I[Isaac Sim / Omniverse Scene]
    J[Workflow and Robotics Experiments]

    A --> B
    A --> C
    A --> D
    B --> E
    C --> E
    D --> E
    E --> F
    E --> G
    F --> H
    G --> H
    E --> I
    I --> J
```

## Input layer

The starter version uses synthetic values such as vehicle speed, cabin temperature, oxygen-supply percentage, monitor readiness, stretcher-lock state, door state, and equipment availability.

## Digital twin state layer

The twin maintains the current state of the ambulance and updates as new simulated events arrive. This demonstrates the difference between a static model and a digital twin that changes over time.

## Operational rule layer

The starter rule engine uses transparent software rules to flag unusual or inconsistent states in the simulation. The examples are for software testing only and are not real-world EMS operating instructions.

## Visualization layer

A future dashboard can show current twin state, recent events, equipment readiness, and alerts. The same state can later drive a 2D floorplan or 3D scene.

## NVIDIA simulation layer

NVIDIA Isaac Sim and Omniverse concepts can extend the project into a spatial simulation with ambulance geometry, equipment placement, collision boundaries, sensors, and robotic or assistive-device models.

## Sim-to-real boundary

A virtual model is useful for testing ideas safely, but it cannot be assumed to reproduce every real-world factor. Any future physical implementation would require separate engineering, safety, and domain review.
