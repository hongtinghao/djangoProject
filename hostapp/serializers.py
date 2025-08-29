from rest_framework import serializers
from .models import City, DataCenter, Host, HostStat


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = '__all__'


class DataCenterSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name', read_only=True)

    class Meta:
        model = DataCenter
        fields = '__all__'


class HostSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name', read_only=True)
    data_center_name = serializers.CharField(source='data_center.name', read_only=True)

    class Meta:
        model = Host
        fields = '__all__'
        extra_kwargs = {
            'root_password': {'write_only': True}
        }


class HostStatSerializer(serializers.ModelSerializer):
    city_name = serializers.CharField(source='city.name', read_only=True)
    data_center_name = serializers.CharField(source='data_center.name', read_only=True)

    class Meta:
        model = HostStat
        fields = '__all__'