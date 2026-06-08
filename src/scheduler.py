"""Core scheduling algorithms for Task Scheduler Optimization System."""
from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict, List, Tuple, Optional
import heapq

try:
    from ortools.sat.python import cp_model
except Exception:  # OR-Tools is optional at runtime
    cp_model = None


@dataclass
class Task:
    name: str
    priority: int
    deadline: int
    duration: int
    profit: int
    skill: str = "general"
    resource: str = "worker"
    dependencies: str = ""

    def validate(self) -> None:
        if not self.name.strip():
            raise ValueError("Task name cannot be empty")
        if self.priority < 1 or self.priority > 5:
            raise ValueError(f"Priority must be between 1 and 5 for {self.name}")
        if self.deadline <= 0:
            raise ValueError(f"Deadline must be positive for {self.name}")
        if self.duration <= 0:
            raise ValueError(f"Duration must be positive for {self.name}")
        if self.profit < 0:
            raise ValueError(f"Profit cannot be negative for {self.name}")

    def dependency_list(self) -> List[str]:
        if not self.dependencies:
            return []
        return [x.strip() for x in self.dependencies.split(";") if x.strip()]


def validate_tasks(tasks: List[Task]) -> None:
    seen = set()
    for task in tasks:
        task.validate()
        if task.name in seen:
            raise ValueError(f"Duplicate task name: {task.name}")
        seen.add(task.name)
    for task in tasks:
        for dep in task.dependency_list():
            if dep not in seen:
                raise ValueError(f"{task.name} depends on unknown task {dep}")


def greedy_schedule(tasks: List[Task], working_hours: int = 8) -> Tuple[List[Dict], Dict]:
    """Baseline DSA heuristic: sort by deadline and use a heap score.

    The algorithm respects simple dependency ordering by repeatedly selecting
    available tasks. Among available tasks, it prefers earlier deadlines,
    higher priority, and higher profit per hour.
    """
    validate_tasks(tasks)
    remaining = {task.name: task for task in tasks}
    completed = set()
    timeline: List[Dict] = []
    current_time = 0
    day = 1
    hour_in_day = 0

    while remaining:
        heap = []
        for task in remaining.values():
            if all(dep in completed for dep in task.dependency_list()):
                score = -(task.priority * 100 + task.profit / task.duration)
                heapq.heappush(heap, (task.deadline, score, task.duration, task.name, task))

        if not heap:
            raise ValueError("Cyclic dependency detected. No task can be scheduled.")

        _, _, _, _, task = heapq.heappop(heap)
        if hour_in_day + task.duration > working_hours:
            day += 1
            current_time = (day - 1) * working_hours
            hour_in_day = 0

        start = current_time
        finish = current_time + task.duration
        lateness = max(0, finish - task.deadline)
        status = "completed" if finish <= task.deadline else "late"
        timeline.append({
            **asdict(task),
            "start": start,
            "finish": finish,
            "day": day,
            "status": status,
            "lateness": lateness,
            "earned_profit": task.profit if status == "completed" else 0,
        })
        current_time = finish
        hour_in_day += task.duration
        completed.add(task.name)
        del remaining[task.name]

    return timeline, summarize(timeline)


def cpsat_schedule(tasks: List[Task], working_hours: int = 8, max_horizon: Optional[int] = None) -> Tuple[List[Dict], Dict]:
    """Constraint solver version using CP-SAT.

    Objective: maximize completed profit and priority reward while minimizing lateness.
    It models one shared machine/resource timeline. This is intentionally readable
    for a DSA course project; resource-specific capacity can be extended later.
    """
    if cp_model is None:
        return greedy_schedule(tasks, working_hours)

    validate_tasks(tasks)
    horizon = max_horizon or sum(t.duration for t in tasks) + max(t.deadline for t in tasks)
    model = cp_model.CpModel()

    starts, ends, intervals, late_vars = {}, {}, {}, {}
    for t in tasks:
        starts[t.name] = model.NewIntVar(0, horizon, f"start_{t.name}")
        ends[t.name] = model.NewIntVar(0, horizon, f"end_{t.name}")
        intervals[t.name] = model.NewIntervalVar(starts[t.name], t.duration, ends[t.name], f"interval_{t.name}")
        late_vars[t.name] = model.NewIntVar(0, horizon, f"late_{t.name}")
        model.Add(ends[t.name] == starts[t.name] + t.duration)
        model.Add(late_vars[t.name] >= ends[t.name] - t.deadline)
        model.Add(late_vars[t.name] >= 0)

    model.AddNoOverlap(list(intervals.values()))
    for t in tasks:
        for dep in t.dependency_list():
            model.Add(ends[dep] <= starts[t.name])

    # Weighted objective. Lower is better.
    objective_terms = []
    for t in tasks:
        objective_terms.append(late_vars[t.name] * 100)
        objective_terms.append(ends[t.name])
        objective_terms.append(-t.profit * t.priority)
    model.Minimize(sum(objective_terms))

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 5
    result = solver.Solve(model)
    if result not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return greedy_schedule(tasks, working_hours)

    rows = []
    for t in tasks:
        start = solver.Value(starts[t.name])
        finish = solver.Value(ends[t.name])
        day = start // working_hours + 1
        lateness = max(0, finish - t.deadline)
        status = "completed" if finish <= t.deadline else "late"
        rows.append({
            **asdict(t),
            "start": start,
            "finish": finish,
            "day": day,
            "status": status,
            "lateness": lateness,
            "earned_profit": t.profit if status == "completed" else 0,
        })
    rows.sort(key=lambda x: x["start"])
    return rows, summarize(rows)


def summarize(timeline: List[Dict]) -> Dict:
    total_tasks = len(timeline)
    completed = sum(1 for row in timeline if row["status"] == "completed")
    late = total_tasks - completed
    total_profit = sum(row["earned_profit"] for row in timeline)
    possible_profit = sum(row["profit"] for row in timeline)
    total_lateness = sum(row["lateness"] for row in timeline)
    return {
        "total_tasks": total_tasks,
        "completed_on_time": completed,
        "late_tasks": late,
        "total_profit": total_profit,
        "possible_profit": possible_profit,
        "profit_rate": round((total_profit / possible_profit) * 100, 2) if possible_profit else 0,
        "total_lateness": total_lateness,
        "makespan": max((row["finish"] for row in timeline), default=0),
    }
