from django.db import IntegrityError, connection
from django.shortcuts import redirect, render


# routes with their stops (used in trip list and add trip)
ROUTES_SQL = """
    SELECT r.route_id, r.route_type,
           STRING_AGG(s.stop_name, ' -> ' ORDER BY rs.stop_no) AS stops
    FROM route r
    JOIN routestop rs ON rs.route_id = r.route_id
    JOIN stop s ON s.stop_id = rs.stop_id
    GROUP BY r.route_id, r.route_type
    ORDER BY r.route_id
"""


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
            ORDER BY t.trip_id
        """)
        trips = cur.fetchall()

        cur.execute(ROUTES_SQL)
        routes = cur.fetchall()

        cur.execute("""
            SELECT stop_name, is_local, is_intertown
            FROM stop
            ORDER BY stop_name
        """)
        stations = cur.fetchall()

    return render(request, 'core/trip_list.html', {
        'trips': trips,
        'routes': routes,
        'stations': stations,
    })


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
                    SELECT tm.series, r.route_type
                    FROM train tr
                    JOIN trainmodel tm ON tm.model_code = tr.model_id
                    JOIN route r ON r.route_id = %s
                    WHERE tr.train_id = %s
                """, [route_id, train_id])
                series, route_type = cur.fetchone()
            if series == 'S' and route_type != 'Local':
                errors.append(
                    f'Train {train_id} is an S-series train, so it can only run Local routes.')
            if series == 'A' and route_type != 'Inter-town':
                errors.append(
                    f'Train {train_id} is an A-series train, so it can only run Inter-town routes.')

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
        cur.execute(ROUTES_SQL)
        routes = cur.fetchall()

    return render(request, 'core/trip_form.html', {
        'trains': trains,
        'routes': routes,
        'errors': errors,
    })
