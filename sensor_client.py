import random
import time
import requests
import socket

SERVER_URL = "http://127.0.0.1:5000/data"

def get_local_ip()
    hostname = socket.gethostname()
    return socket.gethostbyname(hostname)

def generate_sensor_data()
    return {
        "device_ip": get_local_ip(),
        "heart_rate": random.randint(60, 110),
        "oxygen": random.randint(94, 100)
    }

def send_data(data):
    try:
        response = requests.post(SERVER_URL, json=data)
        print("Sent:", data, " | Status:", response.status_code)
    except Exception as e:
        print("Network error:", e)

if __name__ == "__main__":
    while True:
        sensor_data = generate_sensor_data()
        send_data(sensor_data)
        time.sleep(5)
        
        

