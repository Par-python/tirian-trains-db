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
ORDER BY t.trip_id;

-- All trains and its model
SELECT train_id, model_id
FROM train
ORDER BY train_id;

-- Every route with its stops in order
SELECT r.route_id, r.route_type,
       STRING_AGG(s.stop_name, ' -> ' ORDER BY rs.stop_no) AS stops
FROM route r
JOIN routestop rs ON rs.route_id = r.route_id
JOIN stop s ON s.stop_id = rs.stop_id
GROUP BY r.route_id, r.route_type
ORDER BY r.route_id;

-- Check for doubling booking
SELECT trip_id
FROM trip
WHERE train_id = 451621
    AND service_date = '2026-12-11'
    AND departure_time < '08:20'
    AND arrival_time > '08:05';

-- Train series and route type
SELECT tm.series, r.route_type
FROM train tr
JOIN trainmodel tm ON tm.model_code = tr.model_id
JOIN route r ON r.route_id = 1
WHERE tr.train_id = 16176;

-- All stations and which system 
SELECT stop_name, is_local, is_intertown
FROM stop
ORDER BY stop_name;
