from django.db import models

class TrainModel(models.Model):
    model_code = models.CharField(max_length=20, primary_key=True)
    max_speed_kph = models.IntegerField()
    no_of_seats = models.IntegerField()
    no_of_toilets = models.IntegerField()
    reclining_seats = models.BooleanField(default=False)
    folding_tables = models.BooleanField(default=False)
    vending_machines = models.BooleanField(default=False)
    luggage_storage = models.BooleanField(default=False)
    disability_access = models.BooleanField(default=False)
    food_service = models.BooleanField(default=False)
    series = models.CharField(max_length=1)

class Train(models.Model):
    train_id = models.AutoField(primary_key=True)
    model = models.ForeignKey(TrainModel, on_delete=models.CASCADE)

class Crew(models.Model):
    crew_id = models.AutoField(primary_key=True)
    last_name = models.CharField(max_length=50)
    given_name = models.CharField(max_length=50)
    middle_initial = models.CharField(max_length=5, blank=True)

class MaintenanceRecord(models.Model):
    maintenance_id = models.AutoField(primary_key=True)
    train = models.ForeignKey(Train, on_delete=models.CASCADE)
    crew = models.ForeignKey(Crew, on_delete=models.PROTECT)
    maintenance_date = models.DateField()
    condition = models.CharField(max_length=50)

class MaintenanceTask(models.Model):
    maintenance = models.ForeignKey(MaintenanceRecord, on_delete=models.CASCADE)
    task = models.CharField(max_length=100)
    class Meta:
        unique_together = (("maintenance", "task"),)

class Route(models.Model):
    route_id = models.AutoField(primary_key=True)
    route_type = models.CharField(max_length=20)

class Stop(models.Model):
    stop_id = models.AutoField(primary_key=True)
    stop_name = models.CharField(max_length=100)
    is_local = models.BooleanField(default=False)
    is_intertown = models.BooleanField(default=False)

class RouteStop(models.Model):
    route_stop_id = models.AutoField(primary_key=True)
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    stop = models.ForeignKey(Stop, on_delete=models.CASCADE)
    stop_no = models.IntegerField()

class Trip(models.Model):
    trip_id = models.AutoField(primary_key=True)
    train = models.ForeignKey(Train, on_delete=models.PROTECT)
    route = models.ForeignKey(Route, on_delete=models.PROTECT)
    service_date = models.DateField()
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    cost = models.DecimalField(max_digits=8, decimal_places=2)

class Passenger(models.Model):
    passenger_id = models.AutoField(primary_key=True)
    last_name = models.CharField(max_length=50)
    given_name = models.CharField(max_length=50)
    middle_initial = models.CharField(max_length=5, blank=True)
    birth_date = models.DateField()
    gender = models.CharField(max_length=10)

class Ticket(models.Model):
    ticket_id = models.AutoField(primary_key=True)
    passenger = models.ForeignKey(Passenger, on_delete=models.CASCADE)
    purchase_date = models.DateField()

class Itinerary(models.Model):
    itinerary_id = models.AutoField(primary_key=True)
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE)
    trip = models.ForeignKey(Trip, on_delete=models.PROTECT)
    leg_no = models.IntegerField()
    line_cost = models.DecimalField(max_digits=8, decimal_places=2)


# Create your models here.
