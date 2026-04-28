import json, time, random

from azure.cosmos import CosmosClient

COSMOS_URL = "https://ccviot.documents.azure.com:443/"

COSMOS_KEY  = "Z6f7BVMt3I26aAz1SfA5bRvuEKN7QogEbresVVLV2BjY68l0UtXOLyOyjzga2zOQdF8RYSE1xSBDACDbERFVDQ=="

client    = CosmosClient(COSMOS_URL, COSMOS_KEY)

container = client.get_database_client("iotdb").get_container_client("readings")

while True:

    data = {

        "id":        str(random.randint(1, 999999)),

        "device_id": "room_101",

        "value":     random.randint(0, 600),

        "alert":     False,

        "timestamp": time.time()

    }

    if data["value"] > 500:

        data["alert"] = True

    container.upsert_item(data)

    print(f"Saved: {data}")

    time.sleep(5)
