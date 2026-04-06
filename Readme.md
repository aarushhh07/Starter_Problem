# Fake API call generation and analysis
This repository containes code to simulate API logs and then analyze them.

## Problem Statement

### Background
Imagine you're building an application that calls multiple external APIs (e.g., Apollo, HubSpot, ClearBit) to fetch data. Sometimes these APIs are fast, sometimes slow, and sometimes they fail entirely. You need a way to understand how each API is performing.

### Your Task
Write a script in any language you're comfortable with (Python, Node.js, etc.) that does the following:

### Step 1 - Generate fake API call logs

Each log entry should look like:
```
{
  "timestamp": "2026-04-01T12:00:00Z",
  "api_name": "apollo",
  "success": true,
  "latency_ms": 250
}
```

- Generate 100 entries spread across 3 data providers: Apollo, Hubspot, Clearbit
- Randomly make some calls succeed and some fail
- Randomly assign a latency between 50ms and 2000ms
- Failed calls should generally have higher latency

### Step 2 - Analyze and print a summary

Read through all the generated logs and print a report like:

API Health Report
Apollo     — 95% success  |  avg latency: 230ms
Hubspot    — 80% success  |  avg latency: 450ms
Clearbit   — 99% success  |  avg latency: 120ms


### Guidelines
- No frameworks or databases needed
- Focus on clean, readable code
- Bonus: save the generated logs to a JSON file so you can reuse them later

## Workflow
- Run ```fake_API_calls.py``` to generate 100 fake API logs and save them as a JSON file
- Run ```API_call_analysis``` to print a report analyzing the logs by passing the JSON file