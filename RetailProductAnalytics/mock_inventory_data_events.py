from google.cloud import pubsub_v1
import uuid
import json
from datetime import datetime 
import random
import time

project="assignments-prodject"
topic="inventory-events"

def intialize_pubsub():
    try:
        publisher=pubsub_v1.PublisherClient()
        topic_path = publisher.topic_path(project,topic)
        return publisher, topic_path
    except Exception as e:
        print(f"Failed to intialize the pubsub client:{e}")
        raise

def generate_mock_data(num_of_rows):
    try:
        data=[]
        events = ['STOCK_RESERVED', 'STOCK_RECEIVED', 'ADJUSTED']
        statuses = ["Shipped", "Pending", "Delivered", "Cancelled","Out for Delivery"]
        for _ in range(num_of_rows):
            row_key = str(uuid.uuid4())
            row_data={
                "event_id":row_key,
                "event_type": random.choice(events),
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "sku": random.uniform(1000,10000000),
                "quantity" : random.uniform(10,2000),
                "price" : random.uniform(1,100000) ,
                "status" : random.choice(statuses)
                }
            data.append(row_data)
        return data
    except Exception as e:
        print(f"failed to generate the data: {e}")
        raise

def publish_to_pubsub(publisher, topic_path,data):
    try:
        for record in data:
            message_json =json.dumps(record)
            message_bytes = message_json.encode('utf-8')
            future = publisher.publish(topic_path,data=message_bytes)
            print(f"Data published to the topic path:{topic}")
            print(f"Published Data ->{record}")
        print(f"Published {len(data)} messages successfully.")

    except Exception as e:
        print(f"Faile to publish to pubsub:{e}")

if __name__ == "__main__":
    try :
        publisher, topic_path = intialize_pubsub()
        while True:
            mock_data = generate_mock_data(20)
            publish_to_pubsub(publisher, topic_path, mock_data)
            time.sleep(20)
    except Exception as e:
        print(f"Failed to run the script for the mock_data")
        raise 
        


