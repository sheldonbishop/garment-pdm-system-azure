# Deployment Steps

## 1. Provision Azure Resources
- Create Azure IoT Hub
- Create Storage account / Data Lake
- Create Azure Stream Analytics job
- Create Azure ML workspace
- Create Power BI workspace
- Configure Azure Monitor action groups

## 2. Register Simulated Device
- Add device identity in IoT Hub
- Copy device connection string
- Insert it into simulator.py

## 3. Run Simulator
- pip install -r simulator/requirements.txt
- python simulator/simulator.py

## 4. Configure Stream Analytics
- Add IoT Hub input
- Add Power BI output
- Paste query.sql
- Start job

## 5. Run or Deploy Scoring Service
- pip install -r scoring_service/requirements.txt
- uvicorn app:app --reload
- package for Azure ML online endpoint if desired

## 6. Connect Dashboard
- Build visuals in Power BI from Stream Analytics output

## 7. Configure Alerts
- Create Azure Monitor alert rules
- Link action groups for email, Teams, or webhooks