from celery import shared_task
from django.utils import timezone
from django.conf import settings
from datetime import datetime, timedelta
import random
import string
from .models import Host, HostStat
from .utils import change_root_password


@shared_task(bind=True, max_retries=3)
def change_all_hosts_password(self):
    """每8小时更改所有主机的root密码"""
    try:
        hosts = Host.objects.all()

        for host in hosts:
            if getattr(settings, 'TEST_MODE', False):
                # 测试模式
                new_password = ''.join(random.choices(
                    string.ascii_letters + string.digits + string.punctuation,
                    k=16
                ))
                print(f"测试模式: 将为 {host.ip_address} 更改密码为 {new_password}")
                host.root_password = new_password
                host.last_password_change = timezone.now()
                host.save()
            else:
                # 真实模式
                new_password = ''.join(random.choices(
                    string.ascii_letters + string.digits + string.punctuation,
                    k=16
                ))
                success = change_root_password(host.ip_address, host.root_password, new_password)

                if success:
                    host.root_password = new_password
                    host.last_password_change = timezone.now()
                    host.save()
                else:
                    print(f"无法更改主机 {host.ip_address} 的密码")

        return f"Changed passwords for {len(hosts)} hosts"
    except Exception as exc:
        # 如果任务失败，重试
        raise self.retry(exc=exc, countdown=60)


@shared_task
def generate_daily_host_stats():
    """每天00:00统计主机数量"""
    from django.db.models import Count
    from datetime import date

    today = date.today()

    # 按城市和机房维度统计主机数量
    stats = Host.objects.values('city', 'data_center').annotate(
        host_count=Count('id')
    )

    for stat in stats:
        HostStat.objects.create(
            date=today,
            city_id=stat['city'],
            data_center_id=stat['data_center'],
            host_count=stat['host_count']
        )

    return f"Generated stats for {len(stats)} city/datacenter combinations"