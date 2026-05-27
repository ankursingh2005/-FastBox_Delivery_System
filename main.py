import json
import math

# Read JSON file
with open("data.json", "r") as file:
    data = json.load(file)

warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]


# Distance function
def distance(p1, p2):
    return math.sqrt((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2)


# Convert list format → dictionary format
if isinstance(warehouses, list):
    warehouses = {w["id"]: w["location"] for w in warehouses}

if isinstance(agents, list):
    agents = {a["id"]: a["location"] for a in agents}

for p in packages:
    if "warehouse_id" in p:
        p["warehouse"] = p["warehouse_id"]


# Create report
report = {}

for agent in agents:
    report[agent] = {
        "packages_delivered": 0,
        "total_distance": 0
    }


# Process deliveries
for package in packages:

    warehouse_location = warehouses[
        package["warehouse"]
    ]

    nearest_agent = None
    shortest_distance = float("inf")

    for agent, location in agents.items():

        d = distance(location, warehouse_location)

        if d < shortest_distance:
            shortest_distance = d
            nearest_agent = agent

    destination = package["destination"]

    total_distance = (
        shortest_distance +
        distance(
            warehouse_location,
            destination
        )
    )

    report[nearest_agent]["packages_delivered"] += 1
    report[nearest_agent]["total_distance"] += total_distance


# Calculate efficiency
best_agent = None
best_efficiency = float("inf")

for agent in report:

    delivered = report[agent]["packages_delivered"]
    total = report[agent]["total_distance"]

    if delivered > 0:
        efficiency = total / delivered
    else:
        efficiency = 0

    report[agent]["efficiency"] = round(efficiency, 2)
    report[agent]["total_distance"] = round(total, 2)

    if delivered > 0 and efficiency < best_efficiency:
        best_efficiency = efficiency
        best_agent = agent


report["best_agent"] = best_agent


with open("report.json", "w") as file:
    json.dump(report, file, indent=4)

print("Report generated successfully")
print(report)