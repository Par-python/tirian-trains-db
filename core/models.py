Models
 · PY
from django.db import models
 
 
class TrainModel(models.Model):
    model_code = models.CharField(max_length=20, primary_key=True)
    max_speed_kph = models.PositiveIntegerField()
    no_of_seats = models.PositiveIntegerField()
    no_of_toilets = models.PositiveIntegerField()
    reclining_seats = models.BooleanField()
    folding_tables = models.BooleanField()
    vending_machines = models.BooleanField()
    luggage_storage = models.BooleanField()
    disability_access = models.BooleanField()
    food_service = models.BooleanField()
    series = models.CharField(max_length=1)
 
    class Meta:
        managed = False
        db_table = "trainmodel"
 
 
class Train(models.Model):
    train_id = models.AutoField(primary_key=True)
    model = models.ForeignKey(TrainModel, on_delete=models.PROTECT)
 
    class Meta:
        managed = False
        db_table = "train"
 
 
class Crew(models.Model):
    crew_id = models.AutoField(primary_key=True)
    last_name = models.CharField(max_length=50)
    given_name = models.CharField(max_length=50)
    middle_initial = models.CharField(max_length=5)
 
    class Meta:
        managed = False
        db_table = "crew"
 
 
class MaintenanceRecord(models.Model):
    CONDITIONS = [
        ("Excellent", "Excellent"),
        ("Very Good", "Very Good"),
        ("Good", "Good"),
        ("Fair", "Fair"),
        ("Poor", "Poor"),
    ]
 
    maintenance_id = models.AutoField(primary_key=True)
    maintenance_date = models.DateField()
    condition = models.CharField(max_length=50, choices=CONDITIONS)
    crew = models.ForeignKey(Crew, on_delete=models.PROTECT)
    train = models.ForeignKey(Train, on_delete=models.PROTECT)
 
    class Meta:
        managed = False
        db_table = "maintenancerecord"
 
 
class MaintenanceTask(models.Model):
    id = models.AutoField(primary_key=True)
    task = models.CharField(max_length=100)
    maintenance = models.ForeignKey(MaintenanceRecord, on_delete=models.PROTECT)
 
    class Meta:
        managed = False
        db_table = "maintenancetask"
        constraints = [
            models.UniqueConstraint(
                fields=["maintenance", "task"], name="uniq_maintenance_task"
            )
        ]
 
 
class Route(models.Model):
    ROUTE_TYPES = [
        ("Local", "Local"),
        ("Inter-town", "Inter-town"),
    ]
 
    route_id = models.AutoField(primary_key=True)
    route_type = models.CharField(max_length=20, choices=ROUTE_TYPES)
 
    class Meta:
        managed = False
        db_table = "route"
 
 
class Stop(models.Model):
    stop_id = models.AutoField(primary_key=True)
    stop_name = models.CharField(max_length=100)
    is_local = models.BooleanField()
    is_intertown = models.BooleanField()
 
    class Meta:
        managed = False
        db_table = "stop"
 
 
class RouteStop(models.Model):
    route_stop_id = models.AutoField(primary_key=True)
    stop_no = models.PositiveIntegerField()
    route = models.ForeignKey(Route, on_delete=models.PROTECT)
    stop = models.ForeignKey(Stop, on_delete=models.PROTECT)
 
    class Meta:
        managed = False
        db_table = "routestop"
 
 
class Trip(models.Model):
    trip_id = models.AutoField(primary_key=True)
    service_date = models.DateField()
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    cost = models.DecimalField(max_digits=8, decimal_places=2)
    route = models.ForeignKey(Route, on_delete=models.PROTECT)
    train = models.ForeignKey(Train, on_delete=models.PROTECT)
 
    class Meta:
        managed = False
        db_table = "trip"
 
 
class Passenger(models.Model):
    passenger_id = models.AutoField(primary_key=True)
    last_name = models.CharField(max_length=50)
    given_name = models.CharField(max_length=50)
    middle_initial = models.CharField(max_length=5)
    birth_date = models.DateField()
    gender = models.CharField(max_length=10)
 
    class Meta:
        managed = False
        db_table = "passenger"
 
 
class Ticket(models.Model):
    ticket_id = models.AutoField(primary_key=True)
    purchase_date = models.DateField()
    passenger = models.ForeignKey(Passenger, on_delete=models.PROTECT)
 
    class Meta:
        managed = False
        db_table = "ticket"
 
 
class Itinerary(models.Model):
    itinerary_id = models.AutoField(primary_key=True)
    leg_no = models.PositiveIntegerField()
    line_cost = models.DecimalField(max_digits=8, decimal_places=2)
    ticket = models.ForeignKey(Ticket, on_delete=models.PROTECT)
    trip = models.ForeignKey(Trip, on_delete=models.PROTECT)
 
    class Meta:
        managed = False
        db_table = "itinerary"
 

# Create your models here.
