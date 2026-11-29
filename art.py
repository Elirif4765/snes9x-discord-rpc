import requests
from urllib.parse import quote

BASE_URL = "https://raw.githubusercontent.com/libretro-thumbnails/Nintendo_-_Super_Nintendo_Entertainment_System/master/"
FALLBACK_IMAGE = "snes9x_logo"

short_links = {}

def shorten(url):
    if url in short_links:
        return short_links[url]
    try:
        r = requests.get("https://da.gd/s", params={"url": url}, timeout=5)
        short = r.text.strip()
        if r.ok and short.startswith("https://da.gd/"):
            short_links[url] = short
            return short
        print("shortener failed:", r.status_code, short[:100])
    except requests.RequestException as e:
        print(e)
    return None

def get_box_art(rom_name):
    if not rom_name:
        return FALLBACK_IMAGE

    for char in '&*/:<>?\\|"':
        rom_name = rom_name.replace(char, "_")

    filename = rom_name + ".png"

    for folder in ["Named_Logos", "Named_Boxarts"]:
        url = resolve_image(folder, filename)
        if url:
            short = shorten(url)
            if short:
                return f"https://wsrv.nl/?url={short}&w=512&h=512&fit=contain"
        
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