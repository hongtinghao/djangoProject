# hostapp/utils.py
import paramiko
from django.conf import settings


def change_root_password(host_ip, current_password, new_password):
    """实际更改主机root密码的函数"""
    try:
        # 使用paramiko SSH连接主机并更改密码
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(host_ip, username='root', password=current_password)


        stdin, stdout, stderr = ssh.exec_command(f'echo "root:{new_password}" | chpasswd')
        exit_status = stdout.channel.recv_exit_status()
        ssh.close()

        return exit_status == 0
    except Exception as e:
        print(f"Error changing password for {host_ip}: {e}")
        return False


def is_host_reachable(ip_address):
    """检查主机是否可达"""
    import socket
    try:
        socket.setdefaulttimeout(3)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((ip_address, 22))
        return True
    except socket.error:
        return False