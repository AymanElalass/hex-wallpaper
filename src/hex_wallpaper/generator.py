import math
from PIL import Image

class HexagonGenerator:
    def __init__(self, image_path: str, hex_size: int = 10):
        self.image = Image.open(image_path).convert("RGB")
        self.width, self.height = self.image.size
        self.hex_size = hex_size
        self.hex_width = math.sqrt(3) * self.hex_size
        self.hex_height = 2 * self.hex_size
        self.dx = self.hex_width
        self.dy = self.hex_size * 1.5

    def _get_hex_corners(self, cx, cy):
        points = []
        for i in range(6):
            angle_deg = 60 * i - 30
            angle_rad = math.radians(angle_deg)
            x = cx + self.hex_size * math.cos(angle_rad)
            y = cy + self.hex_size * math.sin(angle_rad)
            points.append(f"{x:.2f},{y:.2f}")
        return " ".join(points)

    def _sample_color(self, cx, cy):
        x = min(max(0, int(cx)), self.width - 1)
        y = min(max(0, int(cy)), self.height - 1)
        return self.image.getpixel((x, y))

    def generate_svg(self, output_path: str = "wallpaper.svg"):
        svg_content = [
            f'<svg width="{self.width}" height="{self.height}" xmlns="http://www.w3.org/2000/svg" version="1.1">'
        ]
        rows = int(self.height / self.dy) + 2
        cols = int(self.width / self.dx) + 2

        for row in range(rows):
            for col in range(cols):
                cx = col * self.dx
                cy = row * self.dy
                if row % 2 == 1:
                    cx += self.dx / 2
                
                if cx < -self.hex_size or cx > self.width + self.hex_size: continue
                if cy < -self.hex_size or cy > self.height + self.hex_size: continue

                r, g, b = self._sample_color(cx, cy)
                points = self._get_hex_corners(cx, cy)
                svg_content.append(f'<polygon points="{points}" fill="rgb({r},{g},{b})" stroke="none" />')

        svg_content.append('</svg>')
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(svg_content))
        return output_path