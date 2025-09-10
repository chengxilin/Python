import base64
import sys
import time
import serial
from typing import List, Union, Optional
from toptica.lasersdk.dlcpro.v3_3_3 import DLCpro, NetworkConnection, DeviceNotFoundError, DecopError, UserLevel



def read_adc_serial(
    port: str,
    baud: int = 57600,
    cmd: str = "Los \n",
    n_samples: int = 1000,
    line_timeout: float = 10.0,
    polling_sleep: float = 0.001,
) -> List[Optional[Union[int, float]]]:
    """
    Read n_samples lines from a serial device using non-blocking reads and busy-wait polling.
    Returns a list of parsed numeric values or None for failed/timeout reads.
    """
    adc = []
    with serial.Serial(port, baud, timeout=0) as ser:  # non-blocking
        ser.reset_input_buffer()
        ser.write(cmd.encode("utf-8"))

        for i in range(n_samples):
            start = time.time()
            buf = b""
            # busy-wait until newline or line_timeout
            while b"\n" not in buf and (time.time() - start) < line_timeout:
                # read available bytes or 1 byte if none reported yet
                chunk = ser.read(ser.in_waiting or 1)
                if chunk:
                    buf += chunk
                else:
                    time.sleep(polling_sleep)
            if not buf:
                adc.append(None)
                continue
            # take up to first newline
            line = buf.split(b"\n", 1)[0]
            try:
                text = line.decode("utf-8", errors="ignore")
            except Exception:
                text = line.decode("latin-1", errors="ignore")
            adc.append(try_parse(text))
    return adc


PORT = "COM20"
BAUD = 57600
N_SAMPLES = 1000
CMD = "Los \n"

samples = read_adc_serial(
        port=PORT,
        baud=BAUD,
        cmd="Los \n",
        n_samples=N_SAMPLES,
        line_timeout=LINE_TIMEOUT,
        polling_sleep=0.001,
    )
    print(len(samples), "samples collected")