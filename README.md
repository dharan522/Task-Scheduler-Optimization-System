# Task Scheduler Optimization System

A complete web-based DSA and optimization project that schedules tasks into an optimized execution timeline while minimizing lateness and maximizing total earned profit/importance score.

## Project Overview

A Task Scheduler Optimization System receives a list of tasks with priority, deadline, execution time, profit score, resource, skill, and dependencies. It validates the tasks, sorts them using scheduling rules, selects the best available task using a priority queue/heap, builds an execution timeline, detects late tasks, and generates performance reports.

This project is designed as a GitHub proof-of-work project for Software Developer, DSA, Backend Developer, System Design, and Coding Interview roles.

## Problem Statement

Given multiple tasks with different priorities, deadlines, durations, and profit values, find an execution order that completes as many important tasks as possible before their deadlines while respecting dependencies and working-hour limits.

## Simple Explanation

Imagine you have many assignments. Some are urgent, some are important, and some take more time. This project decides which task should be done first so that you complete more valuable work before deadlines.

## Technical Explanation

The system models each task as a structured object. It uses validation, dependency checking, sorting, heap-based greedy selection, optional CP-SAT optimization, timeline generation, and report aggregation. The baseline scheduler uses a min-heap ordered by deadline, priority, profit-per-duration, and execution time.

Workflow:

```text
Task Input → Validation → Priority/Deadline Sorting → Scheduling Algorithm → Optimized Task Order → Execution Timeline → Performance Report
```

## Why Scheduling Optimization Matters

Scheduling appears in operating systems, CPU schedulers, cloud resource allocation, project management tools, manufacturing, logistics, cron jobs, and backend job queues. Good scheduling reduces delay, improves resource use, and ensures high-priority work is completed first.

## DSA Concepts Used

- Classes and objects
- Arrays/lists
- Sorting
- Priority Queue / Heap
- Greedy algorithm
- Queue-style execution timeline
- Hash set for completed dependency tracking
- Validation and error handling
- Optional constraint programming using CP-SAT

## Tech Stack Options

### Option A: Easy

- Python
- CLI
- Sorting + Greedy
- CSV output

Best for beginners.

### Option B: Intermediate

- Python + Flask
- HTML/CSS/JavaScript dashboard
- Heap-based scheduler
- Plotly timeline chart
- CSV and text reports

Best for students who want a strong GitHub project.

### Option C: Advanced

- Python + Flask/FastAPI
- CP-SAT or ILP solver
- Multi-resource capacity rules
- Authentication
- Database
- Deployment

Best for portfolio-level optimization projects.

Selected option: **Option B with optional Option C CP-SAT support**.

## Architecture

```text
┌──────────────────────┐
│ Web Dashboard UI     │
│ Task Form + Charts   │
└──────────┬───────────┘
           │ JSON
┌──────────▼───────────┐
│ Flask Backend API    │
│ /api/sample          │
│ /api/schedule        │
└──────────┬───────────┘
           │
┌──────────▼───────────┐
│ Scheduler Engine     │
│ Validation           │
│ Greedy Heap          │
│ Optional CP-SAT      │
└──────────┬───────────┘
           │
┌──────────▼───────────┐
│ Reports + Dashboard  │
│ Timeline             │
│ Missed Tasks         │
│ Profit Score         │
└──────────────────────┘
```

## Algorithm Flow

1. Read task data.
2. Validate task name, priority, deadline, duration, and profit.
3. Check dependency names.
4. Find tasks whose dependencies are already completed.
5. Push available tasks into a heap.
6. Select the best task using deadline, priority, and profit/duration.
7. Place task into the next valid time slot.
8. Mark task as completed or late.
9. Generate summary metrics.
10. Save CSV and text reports.

## Folder Structure

```text
Task-Scheduler-Optimization-System/
│
├── data/                  # Sample task CSV files
├── src/                   # Scheduler and report modules
├── outputs/               # Generated CSV/text reports
├── images/                # Screenshots for README
├── docs/                  # Extra explanation and interview notes
├── static/                # CSS and JavaScript frontend files
├── templates/             # HTML templates
├── tests/                 # Unit tests
├── README.md              # GitHub documentation
├── requirements.txt       # Python dependencies
├── .gitignore             # Git ignore rules
├── app.py                 # Flask web application
└── main.py                # Entry point
```

## Installation Guide

### Python Setup

Install Python 3.10 or above.

### Windows

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

Open the app in your browser:

```text
http://127.0.0.1:5000
```

## Features

- High-level frontend UI/UX dashboard
- Task input table
- Load sample tasks
- Add/remove tasks
- Greedy heap scheduling baseline
- Optional CP-SAT solver
- Deadline miss detection
- Dependency-aware scheduling
- Working-hours rule
- Profit and lateness calculation
- Interactive timeline chart
- CSV report download
- Text report download

## Sample Input

```csv
name,priority,deadline,duration,profit,skill,resource
Design UI,5,4,2,90,frontend,designer
Build API,4,7,3,120,backend,developer
Database Schema,5,5,2,100,database,developer
Testing,3,10,2,80,qa,tester
```

## Sample Output

```text
Completed On Time: 8
Late Tasks: 2
Total Profit: 735
Possible Profit: 960
Profit Rate: 76.56
Total Lateness: 5
Makespan: 20
```

## Virtual Simulation

To simulate scheduling:

1. Click **Load Sample Tasks**.
2. Change priorities, deadlines, durations, and profits.
3. Choose **Greedy Heap Baseline** or **CP-SAT Solver**.
4. Click **Run Optimization**.
5. Observe the timeline chart.
6. Compare completed tasks and late tasks.
7. Download reports from the dashboard.

Screenshots to capture for GitHub:

- Home dashboard
- Task input table
- Optimized timeline chart
- Performance report cards
- Downloaded CSV report

## GitHub Upload Steps

```bash
git init
git add .
git commit -m "Initial commit: Task scheduler optimization system"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Task-Scheduler-Optimization-System.git
git push -u origin main
```

Recommended repository name:

```text
Task-Scheduler-Optimization-System
```

Description:

```text
Web-based DSA project for optimizing task schedules using greedy heap scheduling and CP-SAT solver with an interactive dashboard.
```

GitHub tags:

```text
python flask dsa greedy-algorithm priority-queue heap scheduling optimization cp-sat dashboard
```

## Interview Preparation

### What problem does this solve?

It solves task ordering under deadlines, priorities, execution times, dependencies, and profit values.

### Which DSA concepts are used?

Sorting, heap/priority queue, greedy algorithm, hash sets, lists, and graph-like dependency handling.

### Why use a heap?

A heap efficiently selects the next best available task in `O(log n)` time.

### What is the time complexity?

The greedy baseline is approximately `O(n² log n)` in this readable implementation because available tasks are rebuilt each iteration. It can be improved to `O(n log n)` with dependency graph preprocessing.

### What is the difference between greedy and CP-SAT?

Greedy makes fast local decisions. CP-SAT searches for a globally better schedule using mathematical constraints.

### How can this project be extended?

- Multi-worker resource capacity
- Calendar integration
- Authentication
- Database storage
- Drag-and-drop scheduling
- Cloud deployment
- More advanced dependency graph with topological sorting

## Learning Outcomes

After building this project, you understand how to convert a real-world scheduling problem into data structures, algorithms, backend APIs, frontend visualization, and optimization reports.
