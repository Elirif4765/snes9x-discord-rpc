import time
from pypresence import Presence

CLIENT_ID = "1576204420205518988"

rpc = Presence(CLIENT_ID)
rpc.connect()

rpc.update(name="TESTING_NAME", details="TESTING_DETAILS", start=int(time.time()*1000), small_image="snes9x_logo", small_text="Snes9x", large_image="snes9x_logo", large_text="TESTING_NAME")

try:
    while True:
        time.sleep(15)
except KeyboardInterrupt:
    rpc.clear()
    rpc.close()