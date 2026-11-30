import re
import win32gui

def get_snes9x_title():
    try:
        hwnd = win32gui.FindWindow("Snes9x: WndClass", None)
        if not hwnd:
            return None
        return win32gui.GetWindowText(hwnd) or None
    except win32gui.error:
        return None

def parse_game_title(raw_title):
    if not raw_title or " - snes9x" not in raw_title.lower():
        return None, None

    rom_name = raw_title.rsplit(" - ", 1)[0]
    display_name = re.sub(r"\s*[\(\[].*?[\)\]]", "", rom_name).strip()
    for article in ["The", "A", "An"]:
        tag = f", {article}"
        if tag in display_name:
            part, rest = display_name.split(tag, 1)
            display_name = f"{article} {part}{rest}"
            
    return rom_name, display_name

if __name__ == "__main__":
    print(parse_game_title(get_snes9x_title()))