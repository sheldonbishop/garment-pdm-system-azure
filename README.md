# Azure Predictive Maintenance for Garment Factory Machines

## Overview
This project simulates an end-to-end predictive maintenance platform for garment manufacturing equipment such as industrial sewing machines, cutting machines, and pressing equipment.

The system streams synthetic sensor telemetry into Azure IoT Hub, processes it in real time with Azure Stream Analytics, scores machine health and failure risk with a hybrid model, stores outputs for analysis, and displays live operational KPIs in Power BI with Azure Monitor alerts.

## Business Problem
Garment factories often rely on reactive maintenance, which causes:
- unplanned machine downtime
- missed production targets
- poor maintenance scheduling
- higher maintenance costs
- low visibility into machine health

This project demonstrates how to build a cloud-native predictive maintenance system to detect wear early, estimate remaining useful life, and trigger proactive alerts.

## Architecture
Python Simulator → Azure IoT Hub → Azure Stream Analytics → Azure ML Online Endpoint / Scoring Service → Storage → Power BI Dashboard → Azure Monitor Alerts

## Simulated Telemetry
Each machine emits:
- machine_id
- line_id
- machine_type
- rpm
- current_amp
- motor_temp_c
- vibration_rms
- humidity_pct
- operating_mode
- fabric_type
- maintenance_flag
- timestamp

## Modeling
The scoring layer uses a hybrid approach:
1. State-space / Kalman filter for latent health estimation
2. Machine learning for failure probability and RUL
3. Causal inference notebooks for root-cause analysis

## Azure Services Used
- Azure IoT Hub for secure device telemetry ingestion
- Azure Stream Analytics for real-time feature aggregation
- Azure Machine Learning Online Endpoints for real-time inference
- Azure Storage / SQL / Synapse for persistence
- Power BI for live dashboards
- Azure Monitor for alerts

## Example Output
For each machine, the system produces:
- health_score
- anomaly_score
- failure_probability_24h
- rul_hours
- risk_level

## Project Goals
- simulate realistic machine degradation
- process telemetry in real time
- build a production-style scoring service
- demonstrate monitoring, alerting, and business value

## Getting Started
1. Create Azure resources
2. Register a device in Azure IoT Hub
3. Run the simulator
4. Start the Stream Analytics job
5. Deploy the scoring service
6. Connect Power BI output
7. Configure Azure Monitor alerts

## Business Value
This project shows how a data science consultant can combine time series modeling, anomaly detection, machine learning, causal inference, and Azure cloud engineering to reduce downtime and improve factory operations.