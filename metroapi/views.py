from django.shortcuts import get_object_or_404
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import MetroLine, Station, LineStation, Interchange
from .serializers import (
    MetroLineSerializer, StationSerializer, 
    LineStationSerializer, InterchangeSerializer,
    RouteRequestSerializer, RouteResponseSerializer
)
from .utils import MetroGraph

# metroapi/views.py
class MetroLineViewSet(viewsets.ModelViewSet):
    queryset = MetroLine.objects.all()
    serializer_class = MetroLineSerializer

    @action(detail=True, methods=['get'])
    def stations(self, request, pk=None):
        line = self.get_object()
        stations = Station.objects.filter(linestation__line=line).order_by('linestation__sequence_number')
        serializer = StationSerializer(stations, many=True)
        return Response(serializer.data)
    
class StationViewSet(viewsets.ModelViewSet):
    queryset = Station.objects.all()
    serializer_class = StationSerializer

    @action(detail=False, methods=['get'])
    def all_stations(self, request):
        stations = Station.objects.all()
        serializer = self.get_serializer(stations, many=True)
        return Response(serializer.data)

class LineStationViewSet(viewsets.ModelViewSet):
    queryset = LineStation.objects.all()
    serializer_class = LineStationSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        line_id = self.request.query_params.get('line_id')
        if line_id:
            queryset = queryset.filter(line_id=line_id)
        return queryset

class InterchangeViewSet(viewsets.ModelViewSet):
    queryset = Interchange.objects.all()
    serializer_class = InterchangeSerializer

class RouteViewSet(viewsets.ViewSet):
    def create(self, request):
        serializer = RouteRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        source = serializer.validated_data['source']
        destination = serializer.validated_data['destination']
        preferences = serializer.validated_data.get('preferences', {})

        # Initialize metro graph
        metro_graph = MetroGraph()
        metro_graph.build_graph()

        try:
            path_info = metro_graph.find_shortest_path(source, destination, preferences)
            response_serializer = RouteResponseSerializer(path_info)
            return Response(response_serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)