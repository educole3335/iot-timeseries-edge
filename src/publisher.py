import json
import paho.mqtt.client as mqtt


def publish_example():
    client = mqtt.Client()
    client.connect('localhost', 1883)
    payload = {'device': 'dev1', 'value': 42, 'unit': 'celsius'}
    client.publish('devices/dev1', json.dumps(payload))
    client.disconnect()


def subscribe_and_store():
    client = mqtt.Client()
    client.connect('localhost', 1883)

    def on_message(client, userdata, msg):
        data = json.loads(msg.payload)
        print(f"Received: {data}")
        # placeholder: write to InfluxDB

    client.on_message = on_message
    client.subscribe('devices/#')
    client.loop_forever()


if __name__ == '__main__':
    publish_example()
