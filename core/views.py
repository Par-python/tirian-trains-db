from django.db import IntegrityError, connection
from django.shortcuts import redirect, render


def trip_list(request):
    with connection.cursor() as cur:
        cur.execute("""
            SELECT t.trip_id, t.service_date, t.departure_time, t.arrival_time,
                   t.route_id, r.route_type, t.train_id, t.cost,
                   to_char(t.arrival_time - t.departure_time, 'FMHH24 "hr" MI "min"') AS duration,
                   (SELECT s.stop_name FROM routestop rs JOIN stop s ON s.stop_id = rs.stop_id
                    WHERE rs.route_id = t.route_id ORDER BY rs.stop_no ASC LIMIT 1) AS origin,
                   (SELECT s.stop_name FROM routestop rs JOIN stop s ON s.stop_id = rs.stop_id
                    WHERE rs.route_id = t.route_id ORDER BY rs.stop_no DESC LIMIT 1) AS destination
            FROM trip t
            JOIN route r ON r.route_id = t.route_id
            ORDER BY t.service_date, t.departure_time
        """)
        trips = cur.fetchall()

        cur.execute("""
            SELECT rs.route_id, rs.stop_no, s.stop_name
            FROM routestop rs
            JOIN stop s ON s.stop_id = rs.stop_id
            ORDER BY rs.route_id, rs.stop_no
        """)
        stops = cur.fetchall()
    return render(request, 'core/trip_list.html', {'trips': trips, 'stops': stops})


def trip_add(request):
    errors = []

    if request.method == 'POST':
        train_id = request.POST.get('train_id')
        route_id = request.POST.get('route_id')
        service_date = request.POST.get('service_date')
        departure_time = request.POST.get('departure_time')
        arrival_time = request.POST.get('arrival_time')
        cost = request.POST.get('cost')

        if arrival_time <= departure_time:
            errors.append('Arrival time must be later than departure time.')
        if float(cost) <= 0:
            errors.append('Cost must be greater than 0.')

        if not errors:
            with connection.cursor() as cur:
                cur.execute("""
                    SELECT trip_id
                    FROM trip
                    WHERE train_id = %s
                      AND service_date = %s
                      AND departure_time < %s
                      AND arrival_time > %s
                """, [train_id, service_date, arrival_time, departure_time])
                clash = cur.fetchone()
            if clash:
                errors.append(
                    f'Train {train_id} is already running trip {clash[0]} at that time.')

        if not errors:
            try:
                with connection.cursor() as cur:
                    cur.execute("""
                        INSERT INTO trip (service_date, departure_time, arrival_time,
                                          cost, route_id, train_id)
                        VALUES (%s, %s, %s, %s, %s, %s)
                    """, [service_date, departure_time, arrival_time, cost, route_id, train_id])
                return redirect('trip_list')
            except IntegrityError as e:
                errors.append(f'The database rejected this trip: {e}')

    with connection.cursor() as cur:
        cur.execute("SELECT train_id, model_id FROM train ORDER BY train_id")
        trains = cur.fetchall()
        cur.execute("SELECT route_id, route_type FROM route ORDER BY route_id")
        routes = cur.fetchall()

    return render(request, 'core/trip_form.html', {
        'trains': trains,
        'routes': routes,
        'errors': errors,
    })
