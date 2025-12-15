from django.db import models

class MetroLine(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    color_code = models.CharField(max_length=7, default='#000000')
    operational_status = models.CharField(
        max_length=20,
        choices=[
            ('active', 'Active'),
            ('maintenance', 'Under Maintenance'),
            ('construction', 'Under Construction')
        ],
        default='active'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.code})"

class Station(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    is_interchange = models.BooleanField(default=False)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.code})"

class LineStation(models.Model):
    line = models.ForeignKey(MetroLine, on_delete=models.CASCADE, related_name='stations')
    station = models.ForeignKey(Station, on_delete=models.CASCADE)
    sequence_number = models.PositiveIntegerField()
    distance_from_previous = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    travel_time_from_previous = models.DecimalField(max_digits=4, decimal_places=1, default=2.5)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = [['line', 'sequence_number'], ['line', 'station']]
        ordering = ['line', 'sequence_number']

    def __str__(self):
        return f"{self.station.name} on {self.line.name} (Position: {self.sequence_number})"

class Interchange(models.Model):
    station = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='interchanges')
    from_line = models.ForeignKey(MetroLine, on_delete=models.CASCADE, related_name='from_interchanges')
    to_line = models.ForeignKey(MetroLine, on_delete=models.CASCADE, related_name='to_interchanges')
    transfer_time = models.PositiveIntegerField(default=5)  # in minutes
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['station', 'from_line', 'to_line']

    def __str__(self):
        return f"Interchange at {self.station.name} from {self.from_line.name} to {self.to_line.name}"