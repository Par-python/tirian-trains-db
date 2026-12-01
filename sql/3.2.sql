-- Trip list
SELECT t.trip_id, t.service_date, t.departure_time, t.arrival_time,
       t.route_id, r.route_type, t.train_id, t.cost,
       to_char(t.arrival_time - t.departure_time, 'FMHH24 "hr" MI "min"') AS duration,
       (SELECT s.stop_name FROM routestop rs JOIN stop s ON s.stop_id = rs.stop_id
        WHERE rs.route_id = t.route_id ORDER BY rs.stop_no ASC LIMIT 1) AS origin,
       (SELECT s.stop_name FROM routestop rs JOIN stop s ON s.stop_id = rs.stop_id
        WHERE rs.route_id = t.route_id ORDER BY rs.stop_no DESC LIMIT 1) AS destination
FROM trip t
JOIN route r ON r.route_id = t.route_id
ORDER BY t.service_date, t.departure_time;

-- All trains and its model
SELECT train_id, model_id
FROM train
ORDER BY train_id;

-- Every route and its type
SELECT route_id, route_type
FROM route
ORDER BY route_id;

-- Check for doubling booking
SELECT trip_id
FROM trip
WHERE train_id = 451621
    AND service_date = '2026-12-11'
    AND departure_time < '08:20'
    AND arrival_time > '08:05';

-- All route stops
SELECT rs.route_id, rs.stop_no, s.stop_name
FROM routestop rs
JOIN stop s ON s.stop_id = rs.stop_id
ORDER BY rs.route_id, rs.stop_no;