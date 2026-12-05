-- The 7 flights AEROSCOPE saved in MySQL on 5 December 2024 (rows 48 to 54 of the original table).
-- Run flight_data.sql first, then:  mysql -u root -p flight_data < sample_data.sql
USE flight_data;
INSERT INTO flights (id, flight_number, latitude, longitude, altitude, speed, departure, arrival, status, timestamp) VALUES
(48, 'AI112', 40.1195, 49.7776, 11887, 969, 'Heathrow', 'Indira Gandhi International', 'scheduled', '2024-12-05 00:03:52'),
(49, 'AI647', NULL, NULL, NULL, NULL, 'Chhatrapati Shivaji International (Sahar International)', 'Govardhanpur', 'landed', '2024-12-05 00:11:08'),
(50, '6E847', NULL, NULL, NULL, NULL, 'Madras International (Meenambakkam)', 'Bangalore International Airport', 'landed', '2024-12-05 00:11:29'),
(51, '6E812', NULL, NULL, NULL, NULL, 'Dr. Babasaheb Ambedkar International', 'Netaji Subhas Chandra', 'landed', '2024-12-05 00:15:45'),
(52, 'QP561', 23.3337, 43.385, 10973, 730, 'Chhatrapati Shivaji International (Sahar International)', 'King Abdulaziz International', 'active', '2024-12-05 00:25:28'),
(53, 'QP585', 20.9819, 66.4655, 11278, 900, 'Abu Dhabi International', 'Chhatrapati Shivaji International (Sahar International)', 'active', '2024-12-05 00:27:05'),
(54, 'QP1141', 21.3082, 80.6702, 11582, 774, 'Netaji Subhas Chandra', 'Chhatrapati Shivaji International (Sahar International)', 'scheduled', '2024-12-05 00:27:30');
