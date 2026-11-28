import time
from pypresence import Presence, PyPresenceException
from window import get_snes9x_title, parse_game_title
from art import get_box_art

CLIENT_ID = "1576204420205518988"

rpc = Presence(CLIENT_ID)
rpc.connect()

last_title = None

try:
    while True:
        raw_title = get_snes9x_title()
        try:
            if raw_title != last_title:
                if raw_title is None:
                    rpc.clear()
                else:
                    rom_name, display_name = parse_game_title(raw_title)
                    if rom_name is not None:
                        art_url = get_box_art(rom_name)
                        rpc.update(name=display_name, details="Snes9x", start=int(time.time()*1000), large_image=art_url, large_text=display_name, small_image="snes9x_logo", small_text="Snes9x")
                    else:
                        rpc.update(name="Snes9x", details="Idle", large_image="snes9x_logo", large_text="Snes9x")
        except PyPresenceException as e:
            print(e)
        last_title = raw_title
        time.sleep(3)

except KeyboardInterrupt:
    rpc.clear()
    rpc.close()