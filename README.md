# FastBox Mystery Delivery System

## Overview
FastBox is a Python-based logistics simulator that manages package deliveries between warehouses and delivery agents. The system assigns packages to the nearest agent, simulates deliveries, and generates a delivery report.

## Features
- Read and parse JSON data
- Calculate Euclidean distance
- Assign nearest agent to packages
- Simulate package delivery
- Calculate total distance traveled
- Measure agent efficiency
- Identify best-performing agent
- Generate `report.json`
- Support multiple test cases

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

## Run Project

```bash
python main.py
```

## Formula Used

Euclidean Distance:

d = √((x₂−x₁)² + (y₂−y₁)²)

Efficiency:

Efficiency = Total Distance / Packages Delivered

## Assumptions
- First agent selected if distances are equal
- Packages processed independently
- Return distance not included
- Lower efficiency value indicates better performance
- Agents with zero deliveries are ignored for best agent selection

## Technologies
- Python
- JSON
- Math Library

## Author
Ankur Singh  
B.Tech CSE (AI)
