-- 1. Which devices need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair';

-- 2. How many devices of each type exist?
SELECT device_type, COUNT(*) AS total
FROM devices
GROUP BY device_type;

-- 3. Which active devices are assigned to someone?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Active';