import logging
from pymodbus.client import ModbusSerialClient

# Setup basic logging to see the "Raw" RTU bytes in the terminal
logging.basicConfig()
log = logging.getLogger()
log.setLevel(logging.DEBUG)


def run_rtu_simulation():
    # Configuration for Virtual Serial Port
    # Assuming com0com created a pair: COM3 (ModSim) and COM4 (Python)
    client = ModbusSerialClient(
        port="COM4", baudrate=9600, parity="N", stopbits=1, bytesize=8, timeout=1
    )

    print("Starting Modbus RTU (Serial) Client")

    with client:
        if not client.connect():
            print("[-] Unable to open COM port. Check com0com settings.")
            return

        # Reading Register 40001 via Serial
        # RTU is much slower than TCP; timing is critical here.
        result = client.read_holding_registers(address=0, count=5, device_id=1)

        if not result.isError():
            print(f"[+] RTU Read Success: {result.registers}")
        else:
            print(f"[-] RTU Error: {result}")


if __name__ == "__main__":
    run_rtu_simulation()
