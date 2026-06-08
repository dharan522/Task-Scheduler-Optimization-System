# Implementation Plan

## Phase 1: Setup
Create project folders, virtual environment, and dependencies.
Expected output: runnable Flask app.
Common mistake: installing packages globally instead of using a virtual environment.

## Phase 2: Task Input Creation
Create CSV and web input form.
Expected output: tasks can be loaded or typed.
Common mistake: missing required fields.

## Phase 3: Task Validation
Check empty names, invalid priorities, negative profit, and duplicate names.
Expected output: clean task list.
Common mistake: trusting user input without validation.

## Phase 4: Sorting by Deadline/Priority
Use deadline and priority as scheduling keys.
Expected output: urgent and valuable tasks considered first.
Common mistake: sorting by priority only and ignoring deadlines.

## Phase 5: Priority Queue Implementation
Use Python heapq.
Expected output: efficient next-task selection.
Common mistake: forgetting that heapq is a min-heap.

## Phase 6: Scheduling Algorithm
Create greedy and CP-SAT schedulers.
Expected output: optimized timeline.
Common mistake: not handling dependencies.

## Phase 7: Execution Timeline Generation
Calculate start and finish times.
Expected output: visual Gantt-style chart.
Common mistake: off-by-one errors in time calculation.

## Phase 8: Performance Calculation
Calculate completed tasks, late tasks, profit, lateness, and makespan.
Expected output: report cards.
Common mistake: counting late tasks as full profit.

## Phase 9: Report Generation
Save CSV and text outputs.
Expected output: downloadable reports.
Common mistake: forgetting to create output folder.

## Phase 10: GitHub Upload
Write README, add screenshots, commit, and push.
Expected output: portfolio-ready repository.
Common mistake: pushing without README or screenshots.
