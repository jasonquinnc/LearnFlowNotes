from datetime import datetime, timedelta

BASE_SPRINT = 2


def build_schedule(start_date: str, sprint_hours: int):
    start = datetime.fromisoformat(start_date)
    slots = []
    for idx in range(3):
        slot_time = start + timedelta(days=idx * BASE_SPRINT)
        slots.append(
            {
                "title": f"Sprint {idx+1}",
                "date": slot_time.strftime("%Y-%m-%d"),
                "focus": f"{sprint_hours}h deep dive"
            }
        )
    return slots


if __name__ == "__main__":
    plan = build_schedule("2023-06-01T19:00:00", 2)
    for record in plan:
        print(record)
