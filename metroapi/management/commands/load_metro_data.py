from django.core.management.base import BaseCommand
from metroapi.models import MetroLine, Station, LineStation, Interchange

class Command(BaseCommand):
    help = 'Load complete Hyderabad Metro dataset'
    
    def handle(self, *args, **options):
        self.stdout.write("Loading complete Hyderabad Metro data...")
        
        # Clear existing data
        MetroLine.objects.all().delete()
        Station.objects.all().delete()
        
        # Create all metro lines
        red_line = MetroLine.objects.create(
            name="Red Line",
            code="L1",
            color_code="#FF0000",
            operational_status="active"
        )
        
        blue_line = MetroLine.objects.create(
            name="Blue Line",
            code="L3",
            color_code="#0000FF",
            operational_status="active"
        )
        
        green_line = MetroLine.objects.create(
            name="Green Line",
            code="L2",
            color_code="#00FF00",
            operational_status="active"
        )

        # Red Line (L1) Stations
        red_stations = [
            {"name": "Miyapur", "code": "MYP", "seq": 1, "distance": 0.0},
            {"name": "JNTU College", "code": "JNTC", "seq": 2, "distance": 1.0},
            {"name": "KPHB Colony", "code": "KPHB", "seq": 3, "distance": 1.2},
            {"name": "Balanagar", "code": "BALA", "seq": 4, "distance": 1.5},
            {"name": "Moosapet", "code": "MOOS", "seq": 5, "distance": 1.3},
            {"name": "Bharat Nagar", "code": "BHAR", "seq": 6, "distance": 1.1},
            {"name": "Erragadda", "code": "ERRA", "seq": 7, "distance": 1.4},
            {"name": "ESI Hospital", "code": "ESI", "seq": 8, "distance": 1.2},
            {"name": "SR Nagar", "code": "SRN", "seq": 9, "distance": 1.3},
            {"name": "Ameerpet", "code": "AMT", "seq": 10, "distance": 1.5, "interchange": True},
            {"name": "Punjagutta", "code": "PUNJ", "seq": 11, "distance": 0.8},
            {"name": "Irrum Manzil", "code": "IRUM", "seq": 12, "distance": 1.0},
            {"name": "Khairatabad", "code": "KHAI", "seq": 13, "distance": 1.2},
            {"name": "Lakdi-ka-pul", "code": "LAKD", "seq": 14, "distance": 1.1},
            {"name": "Assembly", "code": "ASSY", "seq": 15, "distance": 0.9},
            {"name": "Nampally", "code": "NAMP", "seq": 16, "distance": 1.3},
            {"name": "Gandhi Bhavan", "code": "GAND", "seq": 17, "distance": 0.8},
            {"name": "Osmania Medical College", "code": "OMC", "seq": 18, "distance": 0.7},
            {"name": "MG Bus Station", "code": "MGBS", "seq": 19, "distance": 1.0, "interchange": True},
            {"name": "Malakpet", "code": "MALK", "seq": 20, "distance": 1.2},
            {"name": "New Market", "code": "NEWM", "seq": 21, "distance": 1.1},
            {"name": "Musarambagh", "code": "MUSA", "seq": 22, "distance": 1.3},
            {"name": "Dilsukhnagar", "code": "DILS", "seq": 23, "distance": 1.4},
            {"name": "Chaitanyapuri", "code": "CHAI", "seq": 24, "distance": 1.2},
            {"name": "Victoria Memorial", "code": "VICT", "seq": 25, "distance": 1.5},
            {"name": "LB Nagar", "code": "LBN", "seq": 26, "distance": 1.3}
        ]

        # Blue Line (L3) Stations
        blue_stations = [
            {"name": "Nagole", "code": "NAGO", "seq": 1, "distance": 0.0},
            {"name": "Uppal", "code": "UPPL", "seq": 2, "distance": 1.2},
            {"name": "Survey of India", "code": "SOI", "seq": 3, "distance": 1.1},
            {"name": "NGRI", "code": "NGRI", "seq": 4, "distance": 1.3},
            {"name": "Habsiguda", "code": "HABS", "seq": 5, "distance": 0.9},
            {"name": "Tarnaka", "code": "TARN", "seq": 6, "distance": 1.2},
            {"name": "Mettuguda", "code": "METT", "seq": 7, "distance": 0.8},
            {"name": "Secunderabad East", "code": "SCNE", "seq": 8, "distance": 1.1},
            {"name": "Parade Ground", "code": "PARA", "seq": 9, "distance": 1.0},
            {"name": "Paradise", "code": "PRDS", "seq": 10, "distance": 0.9, "interchange": True},
            {"name": "Rasoolpura", "code": "RASO", "seq": 11, "distance": 1.2},
            {"name": "Prakash Nagar", "code": "PRAK", "seq": 12, "distance": 0.8},
            {"name": "Begumpet", "code": "BEGU", "seq": 13, "distance": 1.1, "interchange": True},
            {"name": "Ameerpet", "code": "AMT", "seq": 14, "distance": 1.3, "interchange": True},
            {"name": "Madhura Nagar", "code": "MADH", "seq": 15, "distance": 1.0},
            {"name": "Yusufguda", "code": "YUSU", "seq": 16, "distance": 1.2},
            {"name": "Road No 5 Jubilee Hills", "code": "JUBI", "seq": 17, "distance": 1.1},
            {"name": "Jubilee Hills Check Post", "code": "JHCP", "seq": 18, "distance": 0.9},
            {"name": "Peddamma Gudi", "code": "PEDD", "seq": 19, "distance": 1.0},
            {"name": "Madhapur", "code": "MADP", "seq": 20, "distance": 1.2},
            {"name": "Durgam Cheruvu", "code": "DURG", "seq": 21, "distance": 1.3},
            {"name": "HITEC City", "code": "HITC", "seq": 22, "distance": 0.8},
            {"name": "Raidurg", "code": "RAID", "seq": 23, "distance": 1.1}
        ]

        # Green Line (L2) Stations
        green_stations = [
            {"name": "JBS Parade Ground", "code": "JBS", "seq": 1, "distance": 0.0},
            {"name": "Parade Ground", "code": "PARA", "seq": 2, "distance": 0.8, "interchange": True},
            {"name": "Secunderabad West", "code": "SCNW", "seq": 3, "distance": 1.1},
            {"name": "Gandhi Hospital", "code": "GHOS", "seq": 4, "distance": 1.0},
            {"name": "Musheerabad", "code": "MUSH", "seq": 5, "distance": 1.2},
            {"name": "RTC Cross Roads", "code": "RTCC", "seq": 6, "distance": 0.9},
            {"name": "Chikkadpally", "code": "CHIK", "seq": 7, "distance": 1.1},
            {"name": "Narayanguda", "code": "NARA", "seq": 8, "distance": 0.8},
            {"name": "Sultan Bazar", "code": "SULT", "seq": 9, "distance": 1.0},
            {"name": "MG Bus Station", "code": "MGBS", "seq": 10, "distance": 1.2, "interchange": True}
        ]

        # Create all stations
        def create_stations(line, stations_data):
            prev_station = None
            for data in stations_data:
                station, created = Station.objects.get_or_create(
                    name=data["name"],
                    defaults={
                        'code': data["code"],
                        'is_interchange': data.get("interchange", False)
                    }
                )
                LineStation.objects.create(
                    line=line,
                    station=station,
                    sequence_number=data["seq"],
                    distance_from_previous=data["distance"],
                    travel_time_from_previous=2.5  # Default travel time
                )
                prev_station = station

        create_stations(red_line, red_stations)
        create_stations(blue_line, blue_stations)
        create_stations(green_line, green_stations)

        # Create interchanges
        def create_interchange(station_name, from_line, to_line):
            station = Station.objects.get(name=station_name)
            Interchange.objects.create(
                station=station,
                from_line=from_line,
                to_line=to_line,
                transfer_time=5  # minutes
            )

        # Red-Blue interchanges
        create_interchange("Ameerpet", red_line, blue_line)
        create_interchange("Ameerpet", blue_line, red_line)
        
        # Red-Green interchanges
        create_interchange("MG Bus Station", red_line, green_line)
        create_interchange("MG Bus Station", green_line, red_line)
        
        # Blue-Green interchanges
        create_interchange("Parade Ground", blue_line, green_line)
        create_interchange("Parade Ground", green_line, blue_line)

        self.stdout.write(self.style.SUCCESS("Successfully loaded complete Hyderabad Metro data!"))