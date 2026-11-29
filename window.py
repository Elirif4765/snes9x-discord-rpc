from pywinctl import getAllAppsWindowsTitles
import re

def get_snes9x_title():
    for app_name, titles in getAllAppsWindowsTitles().items():
        if "snes9x" in app_name.lower():
            if titles:
            #     return titles[0]
                for title in titles:
                    if "snes9x" in title.lower():
                        return title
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