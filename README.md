# iot-timeseries-edge

Canal de datos IoT → Time-series con edge processing.

Características:
- MQTT (Mosquitto) para ingesta local
- InfluxDB para almacenamiento time-series
- Grafana para dashboards
- Sin AWS IoT Core ni Timestream
- 100% gratis

Comandos:
- pip install -r requirements.txt
- python src/publisher.py
- pytest
