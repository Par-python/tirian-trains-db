-- TRAIN MODEL
INSERT INTO trainmodel VALUES ('S-737', 120, 70, 7, TRUE, TRUE, TRUE, FALSE, TRUE, FALSE, 'S');
INSERT INTO trainmodel VALUES ('S-732', 110, 90, 4, FALSE, TRUE, TRUE, FALSE, TRUE, FALSE, 'S');
INSERT INTO trainmodel VALUES ('A-330', 100, 80, 3, FALSE, FALSE, FALSE, FALSE, TRUE, FALSE, 'A');
INSERT INTO trainmodel VALUES ('A-320', 220, 150, 8, TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, 'A');
INSERT INTO trainmodel VALUES ('A-220', 260, 200, 10, TRUE, TRUE, TRUE, TRUE, TRUE, TRUE, 'A');

-- TRAIN
INSERT INTO train (train_id, model_id) VALUES (451621, 'S-737');
INSERT INTO train (train_id, model_id) VALUES (451622, 'S-732');
INSERT INTO train (train_id, model_id) VALUES (16176, 'A-330');
INSERT INTO train (train_id, model_id) VALUES (53157, 'A-320');
INSERT INTO train (train_id, model_id) VALUES (23813, 'A-220');

-- CREW
INSERT INTO crew (last_name, given_name, middle_initial) VALUES ('Bustamante', 'Allen Reilan', '');
INSERT INTO crew (last_name, given_name, middle_initial) VALUES ('Muñoz', 'Maria Angelica', '');
INSERT INTO crew (last_name, given_name, middle_initial) VALUES ('Ongsamson', 'Liora', '');
INSERT INTO crew (last_name, given_name, middle_initial) VALUES ('Pardo', 'John Jerome', '');
INSERT INTO crew (last_name, given_name, middle_initial) VALUES ('Yap', 'Ethan', '');

-- MAINTENANCE RECORD
INSERT INTO maintenancerecord (maintenance_date, condition, crew_id, train_id) VALUES ('2016-08-01', 'Excellent', 1, 451621);
INSERT INTO maintenancerecord (maintenance_date, condition, crew_id, train_id) VALUES ('2016-09-01', 'Very Good', 2, 451621);
INSERT INTO maintenancerecord (maintenance_date, condition, crew_id, train_id) VALUES ('2016-10-01', 'Excellent', 3, 451621);
INSERT INTO maintenancerecord (maintenance_date, condition, crew_id, train_id) VALUES ('2026-11-10', 'Good', 4, 16176);
INSERT INTO maintenancerecord (maintenance_date, condition, crew_id, train_id) VALUES ('2026-11-20', 'Fair', 5, 53157);

-- MAINTENANCE TASK
INSERT INTO maintenancetask (maintenance_id, task) VALUES (1, 'Cleaning');
INSERT INTO maintenancetask (maintenance_id, task) VALUES (2, 'Replacement of brakes');
INSERT INTO maintenancetask (maintenance_id, task) VALUES (3, 'Oil change');
INSERT INTO maintenancetask (maintenance_id, task) VALUES (4, 'Brake check');
INSERT INTO maintenancetask (maintenance_id, task) VALUES (5, 'Sliding door repair');

-- STOP
INSERT INTO stop (stop_name, is_local, is_intertown) VALUES ('The Lamp Post', TRUE, FALSE);
INSERT INTO stop (stop_name, is_local, is_intertown) VALUES ('Beavers Dam', TRUE, FALSE);
INSERT INTO stop (stop_name, is_local, is_intertown) VALUES ('Allies Enclave', TRUE, TRUE);
INSERT INTO stop (stop_name, is_local, is_intertown) VALUES ('The Wardrobe', TRUE, FALSE);
INSERT INTO stop (stop_name, is_local, is_intertown) VALUES ('Cauldron Pool', FALSE, TRUE);
INSERT INTO stop (stop_name, is_local, is_intertown) VALUES ('Cherry Tree', FALSE, TRUE);
INSERT INTO stop (stop_name, is_local, is_intertown) VALUES ('Dancing Lawn', FALSE, TRUE);

-- ROUTE
INSERT INTO route (route_type) VALUES ('Local');
INSERT INTO route (route_type) VALUES ('Inter-town');
INSERT INTO route (route_type) VALUES ('Inter-town');
INSERT INTO route (route_type) VALUES ('Inter-town');
INSERT INTO route (route_type) VALUES ('Inter-town');

-- ROUTE STOP (route_id, stop_id, stop_no)
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (1, 1, 1);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (1, 2, 2);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (1, 3, 3);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (1, 4, 4);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (2, 3, 1);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (2, 5, 2);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (3, 3, 1);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (3, 7, 2);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (4, 5, 1);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (4, 6, 2);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (5, 5, 1);
INSERT INTO routestop (route_id, stop_id, stop_no) VALUES (5, 3, 2);

-- TRIP
INSERT INTO trip (service_date, departure_time, arrival_time, cost, route_id, train_id) VALUES ('2026-12-11', '09:41', '11:48', 6, 2, 16176);
INSERT INTO trip (service_date, departure_time, arrival_time, cost, route_id, train_id) VALUES ('2026-12-11', '12:48', '16:48', 25, 3, 53157);
INSERT INTO trip (service_date, departure_time, arrival_time, cost, route_id, train_id) VALUES ('2026-12-11', '12:00', '18:30', 20, 4, 23813);
INSERT INTO trip (service_date, departure_time, arrival_time, cost, route_id, train_id) VALUES ('2026-12-11', '08:00', '08:15', 2, 1, 451621);
INSERT INTO trip (service_date, departure_time, arrival_time, cost, route_id, train_id) VALUES ('2026-12-12', '14:00', '16:07', 6, 5, 16176);

-- PASSENGER
INSERT INTO passenger (last_name, given_name, middle_initial, birth_date, gender) VALUES ('Page', 'Larry', 'K', '1972-06-01', 'Male');
INSERT INTO passenger (last_name, given_name, middle_initial, birth_date, gender) VALUES ('Su', 'Lisa', 'E', '2008-03-15', 'Female');
INSERT INTO passenger (last_name, given_name, middle_initial, birth_date, gender) VALUES ('Turing', 'Alan', '', '2006-09-02', 'Male');
INSERT INTO passenger (last_name, given_name, middle_initial, birth_date, gender) VALUES ('Gosling', 'James', 'C', '2007-01-20', 'Male');
INSERT INTO passenger (last_name, given_name, middle_initial, birth_date, gender) VALUES ('Jobs', 'Alex', '', '2007-05-11', 'Female');

-- TICKET
INSERT INTO ticket (purchase_date, passenger_id) VALUES ('2026-12-01', 1);
INSERT INTO ticket (purchase_date, passenger_id) VALUES ('2026-12-01', 2);
INSERT INTO ticket (purchase_date, passenger_id) VALUES ('2026-11-30', 3);
INSERT INTO ticket (purchase_date, passenger_id) VALUES ('2026-11-29', 4);
INSERT INTO ticket (purchase_date, passenger_id) VALUES ('2026-11-28', 5);

-- ITINERARY 
INSERT INTO itinerary (ticket_id, trip_id, leg_no, line_cost) VALUES (1, 1, 1, 6);
INSERT INTO itinerary (ticket_id, trip_id, leg_no, line_cost) VALUES (1, 3, 2, 20);
INSERT INTO itinerary (ticket_id, trip_id, leg_no, line_cost) VALUES (2, 4, 1, 2);
INSERT INTO itinerary (ticket_id, trip_id, leg_no, line_cost) VALUES (3, 2, 1, 25);
INSERT INTO itinerary (ticket_id, trip_id, leg_no, line_cost) VALUES (4, 5, 1, 6);
INSERT INTO itinerary (ticket_id, trip_id, leg_no, line_cost) VALUES (5, 4, 1, 2);