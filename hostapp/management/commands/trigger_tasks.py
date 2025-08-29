from django.core.management.base import BaseCommand
from hostapp.tasks import change_all_hosts_password, generate_daily_host_stats


class Command(BaseCommand):
    help = '手动触发 Celery 任务'

    def handle(self, *args, **options):
        password_result = change_all_hosts_password.delay()
        self.stdout.write(
            self.style.SUCCESS(f'密码更改任务已触发，任务ID: {password_result.id}')
        )

        stats_result = generate_daily_host_stats.delay()
        self.stdout.write(
            self.style.SUCCESS(f'统计生成任务已触发，任务ID: {stats_result.id}')
        )