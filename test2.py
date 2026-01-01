import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Function to generate synthetic user data
def generate_user_data(num_records):
    data = []
    roles = ['Admin', 'User']
    file_types = ['Document', 'Image', 'Video']
    
    # Generate random user data
    for user_id in range(1, num_records + 1):
        role = random.choice(roles)
        location = random.choice(['USA', 'Canada', 'UK'])
        account_creation_date = datetime.now() - timedelta(days=random.randint(30, 365))
        last_login_timestamp = datetime.now() - timedelta(days=random.randint(0, 30))
        file_type = random.choice(file_types)
        file_size = round(random.uniform(1, 100), 2)  # Size in MB
        access_frequency = random.randint(1, 20)
        source_ip = f"192.168.1.{random.randint(1, 254)}"
        
        # Simulating event types
        event_type = random.choice(['Successful Access', 'Failed Access', 'Data Modification'])
        
        # Generate encryption type and breach detection
        encryption_type = random.choice(['AES', 'RSA'])
        breach_detected = random.choice(['Yes', 'No'])
        
        # Calculate anomaly score (simulated)
        anomaly_score = round(np.random.normal(loc=0.5, scale=0.15), 2)  # Normal distribution
        
        # Append the record
        data.append([
            user_id, role, location, account_creation_date, last_login_timestamp, 
            file_type, file_size, access_frequency, event_type, source_ip, 
            encryption_type, breach_detected, anomaly_score
        ])
    
    # Create a DataFrame
    columns = [
        'User ID', 'Role', 'Location', 'Account Creation Date', 'Last Login Timestamp',
        'File Type', 'File Size (MB)', 'Access Frequency', 'Event Type', 'Source IP',
        'Encryption Type', 'Breach Detected', 'Anomaly Score'
    ]
    df = pd.DataFrame(data, columns=columns)
    
    return df

# Generate dataset
num_records = 1000  # Specify the number of records
dataset = generate_user_data(num_records)

# Save to CSV
dataset.to_csv('cloud_data_security_dataset.csv', index=False)

print("Dataset generated and saved as 'cloud_data_security_dataset.csv'.")
