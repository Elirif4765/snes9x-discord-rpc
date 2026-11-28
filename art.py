import requests
from urllib.parse import quote

BASE_URL = "https://raw.githubusercontent.com/libretro-thumbnails/Nintendo_-_Super_Nintendo_Entertainment_System/master/"
FALLBACK_IMAGE = "snes9x_logo"

def get_box_art(rom_name):
    if not rom_name:
        return FALLBACK_IMAGE

    for char in '&*/:<>?\\|"':
        rom_name = rom_name.replace(char, "_")

    filename = rom_name + ".png"

    for folder in ["Named_Logos", "Named_Boxarts"]:
        url = resolve_image(folder, filename)
        if url:
            proxied = f"http://wsrv.nl/?url={url}&w=512&h=512&fit=contain"
            if len(proxied) <= 256:
                return proxied
            if len(url) <= 256:
                return url

    return FALLBACK_IMAGE


def resolve_image(folder, filename):
    for _ in range(5):
        url = BASE_URL + folder + "/" + quote(filename)

        try:
            head = requests.head(url, timeout=5)
            if head.status_code != 200:
                return None

            content_type = head.headers.get("Content-Type", "")
            if "image/" in content_type:
                return url

            target = requests.get(url, timeout=5).text.strip()
            if not target.endswith(".png"):
                return None

            filename = target

        except requests.RequestException as e:
            print(e)
            return None

    return None

    

if __name__ == "__main__":
    print(get_box_art("Legend of Zelda, The - A Link to the Past (USA)"))
    print(get_box_art("Super Mario World (USA)"))
    print(get_box_art("Some Fake Game (USA)"))