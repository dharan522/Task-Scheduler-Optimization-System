from __future__ import annotations
import csv
import json
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file

from src.scheduler import Task, greedy_schedule, cpsat_schedule
from src.report import save_csv, save_text_report

BASE_DIR = Path(__file__).parent
app = Flask(__name__)


def load_sample_tasks():
    tasks = []
    with open(BASE_DIR / "data" / "sample_tasks.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            tasks.append(Task(
                name=row["name"],
                priority=int(row["priority"]),
                deadline=int(row["deadline"]),
                duration=int(row["duration"]),
                profit=int(row["profit"]),
                skill=row.get("skill", "general"),
                resource=row.get("resource", "worker"),
                dependencies=row.get("dependencies", ""),
            ))
    return tasks


def parse_tasks(payload):
    tasks = []
    for item in payload:
        tasks.append(Task(
            name=str(item.get("name", "")).strip(),
            priority=int(item.get("priority", 1)),
            deadline=int(item.get("deadline", 1)),
            duration=int(item.get("duration", 1)),
            profit=int(item.get("profit", 0)),
            skill=str(item.get("skill", "general")).strip() or "general",
            resource=str(item.get("resource", "worker")).strip() or "worker",
            dependencies=str(item.get("dependencies", "")).strip(),
        ))
    return tasks


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/sample")
def sample():
    return jsonify([task.__dict__ for task in load_sample_tasks()])


@app.route("/api/schedule", methods=["POST"])
def schedule():
    try:
        data = request.get_json(force=True)
        tasks = parse_tasks(data.get("tasks", []))
        algorithm = data.get("algorithm", "greedy")
        working_hours = int(data.get("working_hours", 8))
        if algorithm == "cpsat":
            timeline, summary = cpsat_schedule(tasks, working_hours=working_hours)
        else:
            timeline, summary = greedy_schedule(tasks, working_hours=working_hours)

        save_csv(timeline, BASE_DIR / "outputs" / "schedule_report.csv")
        save_text_report(summary, BASE_DIR / "outputs" / "summary_report.txt")
        return jsonify({"timeline": timeline, "summary": summary})
    except Exception as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/download/<report_type>")
def download(report_type):
    if report_type == "csv":
        path = BASE_DIR / "outputs" / "schedule_report.csv"
    else:
        path = BASE_DIR / "outputs" / "summary_report.txt"
    if not path.exists():
        return jsonify({"error": "Run the scheduler first."}), 404
    return send_file(path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
