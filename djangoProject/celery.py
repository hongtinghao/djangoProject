import os
from celery import Celery
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoProject.settings')

app = Celery('djangoProject')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

# 配置定期任务
app.conf.beat_schedule = {
    'change-passwords-every-8-hours': {
        'task': 'hostapp.tasks.change_all_hosts_password',
        'schedule': 28800,  # 8小时
    },
    'generate-daily-stats': {
        'task': 'hostapp.tasks.generate_daily_host_stats',
        'schedule': 86400,  # 24小时
    },
}