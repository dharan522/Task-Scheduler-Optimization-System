from src.scheduler import Task, greedy_schedule


def test_greedy_schedule_basic():
    tasks = [
        Task("A", 5, 3, 1, 100),
        Task("B", 3, 5, 2, 80),
    ]
    timeline, summary = greedy_schedule(tasks)
    assert len(timeline) == 2
    assert summary["total_tasks"] == 2
