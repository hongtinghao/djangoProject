from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
import socket

from .models import City, DataCenter, Host
from .serializers import CitySerializer, DataCenterSerializer, HostSerializer


class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializer


class DataCenterViewSet(viewsets.ModelViewSet):
    queryset = DataCenter.objects.all()
    serializer_class = DataCenterSerializer


class HostViewSet(viewsets.ModelViewSet):
    queryset = Host.objects.all()
    serializer_class = HostSerializer

    @action(detail=True, methods=['get'])
    def ping(self, request, pk=None):
        """检查主机是否ping可达"""
        host = self.get_object()

        try:
            socket.setdefaulttimeout(3)
            socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host.ip_address, 22))
            reachable = True
        except socket.error:
            reachable = False

        return Response({
            'host': host.hostname,
            'ip_address': host.ip_address,
            'reachable': reachable
        })