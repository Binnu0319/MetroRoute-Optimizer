from rest_framework import serializers
from .models import MetroLine, Station, LineStation, Interchange

class MetroLineSerializer(serializers.ModelSerializer):
    class Meta:
        model = MetroLine
        fields = '__all__'

class StationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Station
        fields = '__all__'

class LineStationSerializer(serializers.ModelSerializer):
    station_name = serializers.CharField(source='station.name', read_only=True)
    station_code = serializers.CharField(source='station.code', read_only=True)
    is_interchange = serializers.BooleanField(source='station.is_interchange', read_only=True)

    class Meta:
        model = LineStation
        fields = ['id', 'line', 'station', 'station_name', 'station_code', 
                 'sequence_number', 'distance_from_previous', 
                 'travel_time_from_previous', 'is_interchange']

class InterchangeSerializer(serializers.ModelSerializer):
    station_name = serializers.CharField(source='station.name', read_only=True)
    from_line_name = serializers.CharField(source='from_line.name', read_only=True)
    to_line_name = serializers.CharField(source='to_line.name', read_only=True)

    class Meta:
        model = Interchange
        fields = ['id', 'station', 'station_name', 'from_line', 'from_line_name',
                 'to_line', 'to_line_name', 'transfer_time']

class RouteRequestSerializer(serializers.Serializer):
    source = serializers.CharField(max_length=100)
    destination = serializers.CharField(max_length=100)
    preferences = serializers.JSONField(required=False, default=dict)

class RouteResponseSerializer(serializers.Serializer):
    route = serializers.ListField(child=serializers.CharField())
    totalStations = serializers.IntegerField()
    totalDistance = serializers.DecimalField(max_digits=6, decimal_places=2)
    totalFare = serializers.DecimalField(max_digits=6, decimal_places=2)
    interchanges = serializers.ListField(child=serializers.CharField())
    estimatedTime = serializers.CharField()
    lineChanges = serializers.ListField(child=serializers.DictField())
    breakdown = serializers.DictField()