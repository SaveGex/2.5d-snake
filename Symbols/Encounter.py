import os

from PIL import Image, ImageDraw, ImageFont

class Encounter:
    def __init__(self, range_start=0, range_end=255, charCollection: list[str] | None = None) -> None:
        self.range_start = range_start
        self.range_end = range_end
        self.charCollection = charCollection

        dirname = os.path.dirname(__file__)
        filename = os.path.join(dirname, "../Fonts/Comic Sans MS.ttf")
        self.font = ImageFont.truetype(filename, 40)
        self.cell_width = round(self.font.getlength("M"))
        self.cell_height = sum(self.font.getmetrics())

    def getSymbolsRamp(self) -> list[str]:

        # https://github.com/python-pillow/Pillow/issues/10317
        # Text containing "\r" or other paragraph separators raises "raqm_layout() failed." in 13.0.0
        unorderedCharacters = self.charCollection if self.charCollection is not None else [
            ch for ch in (chr(pos) for pos in range(self.range_start, self.range_end))
            if ch.isprintable()
        ]
        charactersDensityPair: list[tuple[str, int]] = []

        def draw_char(ch) -> Image.Image:
            img = Image.new("L", (self.cell_width, self.cell_height))
            ImageDraw.Draw(img).text((0,0), ch,fill=255, font=self.font)
            return img

        def density(img) -> int:
            return sum(img.tobytes()) / (255 * img.width * img.height)

        for ch in unorderedCharacters:
            img = draw_char(ch)
            z = density(img)
            charactersDensityPair.append((ch, z))

        sortedPairs = sorted(charactersDensityPair, key=lambda pair: pair[1])
        return [ch for ch, _ in sortedPairs]