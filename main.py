import time

from src.scheduler.scheduler_service import SchedulerService
from datetime import datetime, timedelta, timezone

from collector import get_cme_volume
from database.database import save_market_volume


def main():
    volume_data = get_cme_volume()

    save_market_volume(volume_data)

    print("Data saved:")
    print(volume_data)

# def run_global():
#     print("[Global] Collecting weekly calendar...")
#
# def run_manager():
#     print("[Manager] Preparing daily schedule...")
#
# def main():
#     scheduler = SchedulerService(
#         database_path="database/macrostats.db"
#     )
#
#     # Global: воскресенье, 20:00 UTC
#     scheduler.schedule_job(
#         task=run_global,
#         job_id="global_weekly",
#         day_week="sunday",
#         time="20:00"
#     )
#
#     # Manager: ежедневно, 08:00 UTC
#     scheduler.schedule_job(
#         task=run_manager,
#         job_id="manager_daily",
#         day_week="daily",
#         time="08:00"
#     )
#
#     run_time = datetime.now(timezone.utc) + timedelta(minutes=2)
#
#     scheduler.schedule_job(
#         task=test_local,
#         job_id="local_test",
#         run_at=run_time
#     )
#
#     scheduler.start()
#     time.sleep(3)
#
#     print("\n[Scheduler] Remaining jobs:")
#
#     for job in scheduler.get_jobs():
#         print(job.id)
#
#     try:
#         while True:
#             time.sleep(1)
#
#     except KeyboardInterrupt:
#         scheduler.shutdown()
#
# def test_local():
#     print("[Local] Test task executed successfully!")


if __name__ == "__main__":
    main()