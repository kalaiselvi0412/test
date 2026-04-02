# slave.py
from pymodbus.server.sync import StartTcpServer
from pymodbus.datastore import ModbusSlaveContext, ModbusServerContext
import threading
import time

# -----------------------------
# MEMORY (simulate I/O)
# -----------------------------
store = ModbusSlaveContext(
    di = [0]*10,   # inputs (S1,S2,S3)
    co = [0]*10    # outputs (conveyor, piston)
)

context = ModbusServerContext(slaves=store, single=True)


# -----------------------------
# SENSOR SIMULATION
# -----------------------------
def simulate_sensors():
    while True:
        # S1 ON
        store.setValues(2, 0, [1])
        print("S1 ON")
        time.sleep(2)

        store.setValues(2, 0, [0])

        # S2 ON
        store.setValues(2, 1, [1])
        print("S2 ON")
        time.sleep(2)

        store.setValues(2, 1, [0])

        # S3 ON
        store.setValues(2, 2, [1])
        print("S3 ON")
        time.sleep(2)

        store.setValues(2, 2, [0])

        time.sleep(2)


# -----------------------------
# OUTPUT MONITOR
# -----------------------------
def monitor_outputs():
    while True:
        outputs = store.getValues(1, 0, count=5)
        print("OUTPUTS:", outputs)
        time.sleep(1)


# -----------------------------
# START SERVER
# -----------------------------
if __name__ == "__main__":
    print("🚀 SLAVE STARTED (PORT 5020)")

    threading.Thread(target=simulate_sensors, daemon=True).start()
    threading.Thread(target=monitor_outputs, daemon=True).start()

    StartTcpServer(context, address=("0.0.0.0", 5020))