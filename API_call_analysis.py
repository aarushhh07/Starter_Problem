import json

def API_call_analysis(file_path):
    with open(file_path,'r') as file:
        logs=json.load(file)
    
    # Saving the unique API names
    api_names=set()
    for log in logs:
        api_names.add(log["api_name"])
    
    # Making dictionary for statistics
    stats={api_name:{"successful_calls":0,"total_calls":0,"total_latency":0} for api_name in api_names}

    # Computing stats
    for log in logs:
        api_name=log["api_name"]
        stats[api_name]["total_calls"]+=1
        stats[api_name]["total_latency"]+=float(log["latency_ms"])
        stats[api_name]["successful_calls"]+=1 if log["success"] else 0

    return stats
        
def printreport(statistics):

    print("API Health Report")

    for api,statistics in statistics.items():
        success_rate = (statistics["successful_calls"] / statistics["total_calls"]) * 100
        avg_latency = statistics["total_latency"] / statistics["total_calls"]
    
        report_line = f"{api:<10} — {success_rate:.2f}% success  |  avg latency: {avg_latency:.2f}ms"
        print(report_line)


log_file_path="./api_logs.json"
printreport(API_call_analysis(log_file_path))

