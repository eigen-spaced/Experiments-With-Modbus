# Modbus Protocol Integration Lab: TCP & RTU Implementation

## Overview

This project serves as a hands-on technical artifact demonstrating the implementation of the Modbus protocol (the "Latin" of industrial automation). The goal was to establish a robust communication link between a **macOS client** (running Python) and a **Windows Virtual Machine** (simulating an industrial PLC via OpenModSim).

By implementing both TCP and RTU variants, this lab demonstrates proficiency in industrial networking, data persistence, and protocol-specific framing.

---

## Project Structure

### 1. `client_tcp_basic.py` (Script 1)

* **Function:** Establishes a Modbus TCP connection to the remote slave.
* **Key Operations:** Implements **FC01** (Read Coils), **FC03** (Read Holding Registers), and **FC06** (Write Single Register).
* **Best Practices:** Uses Python context managers (`with`) for socket safety and `.isError()` checks to ensure data integrity before processing.

### 2. `data_historian_drift.py` (Script 2)

* **Function:** Acts as a lightweight "Industrial Historian."
* **Technical Feature:** Injects a **Sine Wave** drift into a holding register to simulate real-world sensor fluctuations (e.g., temperature/pressure).
* **Logging:** Polls the slave at 1-second intervals and appends timestamps and values to `modbus_log.csv` for future trend analysis.

### 3. `client_rtu_serial.py` (Script 3)

* **Function:** Simulates a hardware-level serial connection using a virtual COM bridge.
* **Key Learning:** Handles the **RTU Framing** difference, specifically the implementation of the **CRC (Cyclic Redundancy Check)** and serial parameters (9600 Baud, 8N1).

### 4. `register_map.md`

* **Purpose:** The "Single Source of Truth" for the system.
* **Contents:** Documents the Modbus addresses, data types (Boolean vs UINT16), engineering units, and scaling factors.

---

## Technical Hurdles & Solutions

### **The "Offset" Trap (0-based vs 1-based Addressing)**

* **Hurdle:** ModSim uses PLC-style "1-based" addressing (e.g., 40001), while `pymodbus` uses protocol-style "0-based" addressing.
* **Solution:** Implemented an address offset in the Python scripts (targeting address `0` to reach `40001`), documenting this discrepancy in the register map to prevent data misalignment.

### **The Virtual Hardware Wall**

* **Hurdle:** Serial (RTU) ports are hardware-local, making it impossible for a macOS host to "see" a virtual `com0com` port inside a Windows VM without physical adapters.
* **Solution:** Pivoted to a local-loopback architecture within the VM for Script 3, demonstrating an understanding of the hardware-bound nature of RS-485/Serial communication compared to the routable nature of TCP/IP.

### **Network Layer Visibility**

* **Hurdle:** Default VM firewalls and ICMP (Ping) restrictions prevented initial connection.
* **Solution:** Configured Windows Advanced Firewall rules to allow inbound traffic on **Port 502** and enabled ICMPv4 Echo Requests to verify the network "wire" before testing the application layer.

---

## Tech Stack

* **Language:** Python 3.x
* **Library:** `pymodbus`
* **Simulation:** OpenModSim (Windows)
* **Virtualization:** VMware / com0com (Virtual Serial Port Driver)
* **Data Handling:** CSV, Math (Sine wave simulation)

---

## Setup and Running

1. **Configure Slave:** Open OpenModSim in the Windows VM and define Holding Registers (40001-40020).
2. **Verify Network:** Ensure you can `ping` the VM IP from your host.
3. **Run Scripts:**
```bash
pip install pymodbus
python3 client_tcp_basic.py

```

---

### **Final Project Artifacts**

* **[Scripts]**: Clean, robust Python code with error handling.
* **[Data]**: `modbus_log.csv` containing simulated sensor drift.
* **[Docs]**: Professional `register_map.md`.

---
