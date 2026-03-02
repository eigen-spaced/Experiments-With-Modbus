import time
import math
import csv
from datetime import datetime
from pymodbus.client import ModbusTcpClient

SLAVE_IP = "172.16.61.128"
PORT = 502
UNIT_ID = 1
LOG_FILE = "modbus_log.csv"
POLL_INTERVAL = 1.0


def simulate_sine_value(seconds_elapsed: float):
    """Generates a sine wave value between 1000 and 2000."""
    amplitude = 500
    offset = 1500
    # Complete one cycle every 60 seconds
    period = 60

    value = offset + (amplitude * math.sin((2 * math.pi * seconds_elapsed) / period))
    return int(value)


def run_logger():
    print(f"[*] Starting Logger. Writing to {LOG_FILE}...")
    start_time = time.time()

    # Initialize CSV file with headers
    with open(LOG_FILE, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Timestamp", "Elapsed_Sec", "Raw_Hex", "Decimal_Value"])

    with ModbusTcpClient(SLAVE_IP, port=PORT) as client:
        try:
            while True:
                if not client.connect():
                    print("[-] Lost connection. Retrying...")
                    time.sleep(2)
                    continue

                # Calculate the drift value
                elapsed = time.time() - start_time
                sim_value = simulate_sine_value(elapsed)

                # Update the Slave (Write FC06 to Register 40001)
                # This makes the value 'drift' visually in OpenModSim
                _ = client.write_register(address=0, value=sim_value, device_id=UNIT_ID)

                # Read it back (FC03) to confirm
                result = client.read_holding_registers(
                    address=0, count=1, device_id=UNIT_ID
                )

                if not result.isError():
                    val = result.registers[0]
                    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                    print(f"[{timestamp}] Val: {val} (0x{val:04X})")

                    with open(LOG_FILE, mode="a", newline="") as file:
                        writer = csv.writer(file)
                        writer.writerow([timestamp, round(elapsed, 2), hex(val), val])

                time.sleep(POLL_INTERVAL)

        except KeyboardInterrupt:
            print("\n[!] Logging stopped by user.")


if __name__ == "__main__":
    run_logger()
