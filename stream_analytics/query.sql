WITH features AS (
    SELECT
        machine_id,
        line_id,
        machine_type,
        fabric_type,
        System.Timestamp() AS window_end,
        AVG(vibration_rms) AS avg_vibration,
        AVG(motor_temp_c) AS avg_temp,
        AVG(current_amp) AS avg_current,
        AVG(rpm) AS avg_rpm,
        MAX(vibration_rms) AS max_vibration,
        MAX(motor_temp_c) AS max_temp,
        AVG(humidity_pct) AS avg_humidity,
        MAX(maintenance_flag) AS maintenance_flag,
        COUNT(*) AS msg_count
    FROM iothubinput TIMESTAMP BY [timestamp]
    GROUP BY
        machine_id,
        line_id,
        machine_type,
        fabric_type,
        TumblingWindow(second, 30)
)
SELECT *
INTO powerbioutput
FROM features;