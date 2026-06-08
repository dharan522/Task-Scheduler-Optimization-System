# Interview Preparation

## Explain the project in 30 seconds
This is a web-based scheduling optimization system. It takes tasks with deadline, duration, priority, profit, dependencies, skill, and resource data, then produces an optimized execution timeline using a greedy heap baseline and optional CP-SAT solver. It also generates reports and visual charts.

## Key DSA Concepts
- Heap/Priority Queue
- Greedy Algorithm
- Sorting
- Hash Set
- List processing
- Dependency validation

## Complexity
The readable greedy version is about O(n² log n). It can be optimized with graph preprocessing and indegree tracking.

## System Design Angle
Frontend sends tasks to Flask API. Backend validates and schedules tasks. Reports are saved as CSV/text. Dashboard displays summary metrics and timeline visualization.
