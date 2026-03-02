from pymodbus.client import ModbusTcpClient
from datetime import datetime

SLAVE_IP = "172.16.61.128"
PORT = 502
UNIT_ID = 1

def run_modbus_client():
    # Use context manager for robust connection handling
    with ModbusTcpClient(SLAVE_IP, port=PORT) as client:
        if not client.connect():
            print(f"[-] Connection failed to {SLAVE_IP}:{PORT}")
            return

        print(f"[+] Connected to {SLAVE_IP} at {datetime.now().strftime('%H:%M:%S')}")

        # Read Coils (FC01) - Reading first 10 coils
        # OpenModSim Address 00001 is Protocol Address 0
        coil_res = client.read_coils(address=0, count=10, device_id=UNIT_ID)

        # Read Holding Registers (FC03) - Reading first 20 registers
        # OpenModSim Address 40001 is Protocol Address 0
        hr_res = client.read_holding_registers(address=0, count=20, device_id=UNIT_ID)

        # Write Single Register (FC06) - Update register 40005 with value 777
        write_res = client.write_register(address=4, value=777, device_id=UNIT_ID)

        print("\n" + "=" * 45)
        print(f"{'MODBUS DATA TYPE':<25} | {'VALUES'}")
        print("-" * 45)

        if not coil_res.isError():
            # Convert boolean list to 1/0 for cleaner table
            coils = [int(b) for b in coil_res.bits[:10]]
            print(f"{'Coils (FC01)':<25} | {coils}")

        if not hr_res.isError():
            print(f"{'Holding Regs (FC03)':<25} | {hr_res.registers}")

        if not write_res.isError():
            print(f"{'Write Status (FC06)':<25} | Success (Wrote 777 to 40005)")

        print("=" * 45 + "\n")


if __name__ == "__main__":
    run_modbus_client()
