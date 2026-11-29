from datetime import datetime, time as datetime_time, timezone
from pathlib import Path
from typing import Callable

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore
from sqlalchemy.engine import URL


class SchedulerService:
    def __init__(self, database_path: str):
        db_path = Path(database_path).resolve()

        if not db_path.parent.exists():
            raise FileNotFoundError(
                f"Database directory not found: {db_path.parent}"
            )

        database_url = URL.create(
            "sqlite",
            database=str(db_path)
        )

        jobstories = {
            "default": SQLAlchemyJobStore(url=database_url)
        }

        self.scheduler = BackgroundScheduler(
            jobstores=jobstories,
            timezone=timezone.utc,
            job_defaults={
                "coalesce": True,
                "max_instances": 1,
                "misfire_grace_time": 300
            }
        )

    def start(self):
        if not self.scheduler.running:
            self.scheduler.start()
            print("[Scheduler] Started (UTC)")

            for job in self.scheduler.get_jobs():
                print(
                    f"[Scheduler] {job.id} | "
                    f"Next run: {job.next_run_time}"
                )

    def shutdown(self):
        if self.scheduler.running:
            self.scheduler.shutdown(wait=True)
            print("[Scheduler] Stopped")

    def schedule_job(
            self,
            task: Callable,
            job_id: str,
            day_week: str = None,
            time: str = None,
            run_at: datetime = None,
            kwargs: dict = None
    ):

        WEEKDAYS = {
            "monday": "mon",
            "tuesday": "tue",
            "wednesday": "wed",
            "thursday": "thu",
            "friday": "fri",
            "saturday": "sat",
            "sunday": "sun",
        }

        if not callable(task):
            raise TypeError("Task must be a callable")

        if not job_id:
            raise ValueError("job_id cannot be empty")

        # Одноразовое задание
        if run_at is not None:

            if day_week is not None or time is not None:
                raise ValueError(
                    "Use either run_at or ray_week + time"
                )

            if run_at.tzinfo is None or run_at.utcoffset() is None:
                raise ValueError(
                    "run_at must be timezone-aware"
                )

            trigger = "date"
            trigger_args = {
                "run_date": run_at.astimezone(timezone.utc)
            }

        # Повторяющееся задание
        else:

            if day_week is None or time is None:
                raise ValueError(
                    "day_week and time are required"
                )

            try:
                parsed_time = datetime_time.fromisoformat(time)
            except ValueError:
                raise ValueError(
                    "time must HH:MM format"
                )

            trigger = "cron"

            trigger_args = {
                "hour": parsed_time.hour,
                "minute": parsed_time.minute
            }

            if day_week.lower() != "daily":
                weekday = WEEKDAYS.get(day_week.lower())

                if weekday is None:
                    raise ValueError(
                        f"Unsupported weekday: {day_week}"
                    )

                trigger_args["day_of_week"] = weekday

        job = self.scheduler.add_job(
            func=task,
            trigger=trigger,
            id=job_id,
            kwargs=kwargs or {},
            replace_existing=True,
            max_instances=1,
            coalesce=True,
            misfire_grace_time=300,
            **trigger_args
        )

        print(f"[Scheduler] Registered: {job_id}")

        return job

    def remove_job(self, job_id: str):
        self.scheduler.remove_job(job_id)
        print(f"[Scheduler] Removed: {job_id}")

    def get_jobs(self):
        return self.scheduler.get_jobs()

