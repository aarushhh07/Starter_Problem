import random
import math
from datetime import datetime, timezone
import json

def API_calls(API_name):
    """Generate fake logs for an API call"""

    # 1. Generating timestamp in the ISO 8601 format
    time=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")

    # 2. Generating latency from mixture of 3 log-normal distributions, parameters are set randomly
    choice=random.choice([1,2,3])
    sample=random.lognormvariate(1.85*choice+1.062,0.5) 
    latency=sample if sample<2000 else 2000.00

    # 3. Generating probability of succes from latency and sampling from bernoulli distribution
    p=1/(1+math.exp(-0.01*(sample-200))) 
    success=False if random.random()<p else True

    return {
        "timestamp":f"{time}",
        "api_name": f"{API_name}",
        "success":success,
        "latency_ms":f"{latency}"
    }



# Generating 100 API Logs using the function

logs_list= [API_calls(random.choice(["Apollo","Hubspot","Clearbit"])) for i in range(100)]

with open('./api_logs.json','w') as file:
    json.dump(logs_list, file, indent=2)