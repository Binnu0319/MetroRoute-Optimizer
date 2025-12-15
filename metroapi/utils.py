from collections import defaultdict
import heapq
from .models import LineStation, Interchange

class MetroGraph:
    def __init__(self):
        self.graph = defaultdict(list)
        self.station_ids = {}
        self.station_names = {}
        self.lines = {}

    def build_graph(self):
        # Clear existing graph
        self.graph = defaultdict(list)
        self.station_ids = {}
        self.station_names = {}
        self.lines = {}

        # Load all line stations
        line_stations = LineStation.objects.select_related('line', 'station').all()
        
        # Create station mappings
        for ls in line_stations:
            self.station_ids[ls.station.name.lower()] = ls.station.id
            self.station_names[ls.station.id] = ls.station.name
            self.lines[ls.station.id] = self.lines.get(ls.station.id, []) + [ls.line.code]

        # Build adjacency list for stations on the same line
        for i in range(len(line_stations) - 1):
            current = line_stations[i]
            next_ls = line_stations[i + 1]
            
            if current.line == next_ls.line:
                # Add bidirectional connection with time as weight
                time = current.travel_time_from_previous
                self.graph[current.station.id].append((
                    next_ls.station.id, 
                    time, 
                    current.line.code
                ))
                self.graph[next_ls.station.id].append((
                    current.station.id, 
                    time, 
                    current.line.code
                ))

        # Add interchanges
        interchanges = Interchange.objects.select_related('station', 'from_line', 'to_line').all()
        for ic in interchanges:
            # Find station IDs for the interchange
            station_id = ic.station.id
            
            # Add transfer connection with transfer time as weight
            self.graph[station_id].append((
                station_id, 
                ic.transfer_time, 
                f"{ic.from_line.code}->{ic.to_line.code}"
            ))

    def find_shortest_path(self, source_name, destination_name, preferences={}):
        optimize_for = preferences.get('optimize_for', 'time')
        
        source = self.station_ids.get(source_name.lower())
        destination = self.station_ids.get(destination_name.lower())
        
        if not source:
            raise ValueError(f"Source station '{source_name}' not found")
        if not destination:
            raise ValueError(f"Destination station '{destination_name}' not found")

        # Dijkstra's algorithm implementation
        heap = []
        heapq.heappush(heap, (0, source, [], None, 0, 0))  # (total_time, current, path, current_line, stations_count, fare)
        
        visited = {}
        path_info = None
        
        while heap:
            total_time, current, path, current_line, stations_count, fare = heapq.heappop(heap)
            
            if current in visited:
                continue
                
            visited[current] = True
            
            new_path = path + [current]
            
            if current == destination:
                path_info = {
                    'path': new_path,
                    'total_time': total_time,
                    'stations_count': stations_count,
                    'fare': fare,
                    'line_changes': self._get_line_changes(new_path)
                }
                break
                
            for neighbor, weight, line_info in self.graph[current]:
                if neighbor in visited:
                    continue
                    
                new_stations_count = stations_count
                new_fare = fare
                new_total_time = total_time + weight
                
                # Determine if this is a line change
                if '->' in line_info:  # This is an interchange
                    from_line, to_line = line_info.split('->')
                    new_current_line = to_line
                else:
                    new_current_line = line_info
                
                # Update stations count if moving to a new station (not self)
                if neighbor != current:
                    new_stations_count += 1
                    
                    # Calculate fare
                    if new_stations_count <= 2:
                        new_fare = 10  # Base fare
                    else:
                        new_fare += 5  # Additional station fare
                        
                    # Add interchange penalty if line changed
                    if current_line and new_current_line and current_line != new_current_line:
                        new_fare += 2  # Interchange penalty
                
                heapq.heappush(
                    heap, 
                    (new_total_time, neighbor, new_path, new_current_line, new_stations_count, new_fare)
                )
        
        if not path_info:
            raise ValueError("No route found between the specified stations")
        
        # Prepare response
        station_names = [self.station_names[station_id] for station_id in path_info['path']]
        interchanges = list(set([
            self.station_names[path_info['path'][i]] 
            for i in range(1, len(path_info['path']) - 1)
            if '->' in self._get_edge_type(path_info['path'][i-1], path_info['path'][i])
        ]))
        
        return {
            'route': station_names,
            'totalStations': path_info['stations_count'],
            'totalDistance': self._calculate_total_distance(path_info['path']),
            'totalFare': path_info['fare'],
            'interchanges': interchanges,
            'estimatedTime': f"{path_info['total_time']} minutes",
            'lineChanges': path_info['line_changes'],
            'breakdown': {
                'base_fare': 10,
                'station_fare': max(0, (path_info['stations_count'] - 2)) * 5,
                'interchange_penalty': len(path_info['line_changes']) * 2
            }
        }
    
    def _get_edge_type(self, station1, station2):
        for neighbor, weight, line_info in self.graph[station1]:
            if neighbor == station2:
                return line_info
        return None
    
    def _get_line_changes(self, path):
        line_changes = []
        current_line = None
        
        for i in range(len(path) - 1):
            edge_type = self._get_edge_type(path[i], path[i+1])
            
            if '->' in edge_type:  # Interchange
                from_line, to_line = edge_type.split('->')
                line_changes.append({
                    'from': from_line,
                    'to': to_line,
                    'at': self.station_names[path[i+1]]
                })
                current_line = to_line
            elif edge_type:  # Regular station
                current_line = edge_type
                
        return line_changes
    
    def _calculate_total_distance(self, path):
        total_distance = 0.0
        
        for i in range(len(path) - 1):
            station1 = path[i]
            station2 = path[i+1]
            
            # Find the LineStation connection
            ls = LineStation.objects.filter(
                station_id=station1
            ).select_related('line').first()
            
            if ls:
                next_ls = LineStation.objects.filter(
                    line=ls.line,
                    sequence_number=ls.sequence_number + 1,
                    station_id=station2
                ).first()
                
                if next_ls:
                    total_distance += float(ls.distance_from_previous)
        
        return round(total_distance, 2)