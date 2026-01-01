import pandas as pd
import random
from datetime import datetime

def generate_data(num_records):
    data = []
    for i in range(num_records):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        source_ip = f"192.168.{random.randint(1, 255)}.{random.randint(1, 255)}"
        destination_ip = f"10.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}"
        protocol = random.choice(['TCP', 'UDP'])
        port = random.randint(1, 65535)
        data_size = random.randint(100, 5000)
        event_type = random.choice(['Normal', 'DoS Attack', 'Unauthorized Access', 'Ransomware Attempt'])
        threat_level = random.choice(['Low', 'Medium', 'High', 'Critical'])
        action_taken = random.choice(['Allowed', 'Banned'])
        
        data.append([i+1,timestamp,source_ip,destination_ip,
                      protocol,port,data_size,event_type,
                      threat_level,action_taken])
    
    return pd.DataFrame(data,
                        columns=['id','timestamp','source_ip',
                                 'destination_ip','protocol','port',
                                 'data_size','event_type',
                                 'threat_level','action_taken'])

# Generate a dataset with 100 records
dataset = generate_data(100)
print(dataset.head())

