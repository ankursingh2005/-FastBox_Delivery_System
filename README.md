# FastBox Mystery Delivery System

## Project Overview

This project is a Python-based logistics simulator for a fictional delivery company called **FastBox**. The system simulates one day of delivery operations where multiple warehouses, delivery agents, and packages interact.

The program reads data from a JSON file, assigns packages to the nearest delivery agent, simulates deliveries, calculates travel distance, and generates a final report.

---

## Features

- Reads and parses JSON input files
- Calculates Euclidean distance between locations
- Assigns each package to the nearest delivery agent
- Simulates package delivery process
- Calculates total distance traveled by each agent
- Calculates efficiency of each agent
- Identifies the most efficient agent
- Generates and saves report automatically in `report.json`
- Supports multiple test cases

---

## Project Structure


FastBox_Delivery_System
│
├── data.json
├── main.py
├── report.json
├── test_case_1.json
├── test_case_2.json
├── test_case_3.json
├── test_case_4.json
├── test_case_5.json
├── test_case_6.json
├── test_case_7.json
├── test_case_8.json
├── test_case_9.json
├── test_case_10.json


## How to Run

### Step 1: Open terminal in project folder

Move to project directory:


cd FastBox_Delivery_System


### Step 2: Run Python file


python main.py

or

py main.py


---

## Input Format

Example:

```json
{
    "warehouses": {
        "W1":[0,0]
    },

    "agents": {
        "A1":[5,5]
    },

    "packages":[
        {
            "id":"P1",
            "warehouse":"W1",
            "destination":[30,40]
        }
    ]
}
```

---

## Output Format

Example generated report:

```json
{
    "A1":{
        "packages_delivered":2,
        "total_distance":85.32,
        "efficiency":42.66
    },

    "best_agent":"A1"
}
```

---

## Formula Used

Euclidean Distance:

d = √((x₂−x₁)² + (y₂−y₁)²)

Efficiency:

Efficiency = Total Distance / Packages Delivered

Lower efficiency value means better performance because the agent travels less distance per package.

---

## Assumptions Made

Some conditions were not clearly defined in the assignment, so the following assumptions were made:

1. If two agents have equal distance from a warehouse, the first encountered agent is selected.

2. Every package delivery is treated independently.

3. Agents return distance is not included after completing delivery.

4. The most efficient agent is considered the one with the lowest efficiency value.

5. Agents with zero deliveries are not considered for best agent selection.

6. Package routing order follows the order available in the input JSON file.

These assumptions were made based on logical and efficient behavior.

---

## Technologies Used

- Python
- JSON
- Math Library

---

## Author
Ankur Singh
B.Tech CSE (AI)
