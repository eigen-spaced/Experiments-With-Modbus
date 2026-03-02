# Modbus Register Map: Virtual PLC Simulation

**Device ID:** 1

**Protocol:** Modbus TCP (Port 502) / Modbus RTU (9600 8N1)

**Endianness:** Big-Endian (Standard Modbus)

## 1. Coils (Read/Write - Function Codes 01, 05, 15)

These represent single-bit digital states (On/Off).

| Protocol Address | PLC Address | Name | Description | Default |
| --- | --- | --- | --- | --- |
| 0 | 00001 | `SYS_READY` | System heartbeat/readiness indicator | 1 |
| 1 | 00002 | `ALARM_ACTIVE` | General system alarm state | 0 |
| 2 | 00003 | `MOTOR_ENABLE` | Command to enable/disable primary drive | 0 |
| 3-9 | 00004-10 | `SPARE_COIL` | Reserved for future expansion | 0 |

---

## 2. Holding Registers (Read/Write - Function Codes 03, 06, 16)

These 16-bit registers store analog values, setpoints, and system parameters.

| Protocol Address | PLC Address | Name | Data Type | Units | Scale | Description |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 40001 | `PROCESS_VAL` | UINT16 | °C | 0.1 | Simulated drifting temperature (1000 = 100.0°C) |
| 4 | 40005 | `TARGET_RPM` | UINT16 | RPM | 1.0 | Target motor speed setpoint |
| 9 | 40010 | `ERROR_CODE` | UINT16 | N/A | 1.0 | System error status (0 = OK) |
| 19 | 40020 | `CYCLE_COUNT` | UINT16 | cycles | 1.0 | Total operation cycles performed |

---

## Data Interpretation Notes

### **Addressing Offset**

This map follows the standard **PLC 1-based** convention for the "PLC Address" column. However, the Python `pymodbus` implementation uses **0-based** protocol addressing.

* *Example:* To read `40001`, use `client.read_holding_registers(address=0, ...)` in the script.

### **Scaling & Engineering Units**

To maximize precision over a 16-bit integer, some values use a multiplier.

* **Temperature (`PROCESS_VAL`):** The value read from the register must be multiplied by **0.1** to get the actual engineering unit.
* *Formula:* $ActualValue = RawValue \times 0.1$
* *Example:* A register value of `255` equals **25.5°C**.

### **Simulated Drift (Sine Wave)**

Address `40001` is updated via the `data_historian_drift.py` script. It oscillates between **1000 and 2000** (100.0°C to 200.0°C) to simulate a heating element's thermal cycle.

---

## Final Portfolio Steps

1. **Commit:** Add all three scripts and this `register_map.md` to your local folder.
2. **README:** Use the comprehensive README I generated in the previous turn.
3. **Push:** Push to GitHub.

This completes your first professional-grade Modbus Portfolio artifact! You have demonstrated networking, protocol-specific nuances (TCP vs RTU), data logging, and technical documentation.

Since you've mastered these fundamentals, would you like to explore how to read **32-bit Floating Point** values (which span across two registers) in your next project?
