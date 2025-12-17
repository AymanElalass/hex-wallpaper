import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def imports():
    import marimo as mo
    import os
    import sys

    current_dir = os.path.dirname(os.path.abspath(__file__))
    src_dir = os.path.dirname(current_dir)
    if src_dir not in sys.path:
        sys.path.append(src_dir)

    from hex_wallpaper.generator import HexagonGenerator
    return HexagonGenerator, mo


@app.cell
def header(mo):
    mo.md("""
    # ⬢ Hexagonal Wallpaper Generator
    """)
    return


@app.cell
def inputs(mo):
    image_upload = mo.ui.file(kind="button", label="Upload Image (JPG/PNG)")
    size_slider = mo.ui.slider(start=5, stop=100, value=20, step=1, label="Taille Hexagone (px)")
    mo.hstack([image_upload, size_slider], justify="center")
    return image_upload, size_slider


@app.cell
def processing(HexagonGenerator, image_upload, mo, size_slider):
    output_view = mo.md("*En attente d'une image...*")

    if image_upload.value:
        temp_filename = "temp_input.png"
        with open(temp_filename, "wb") as f:
            f.write(image_upload.contents())
        try:
            generator = HexagonGenerator(temp_filename, hex_size=size_slider.value)
            svg_file = generator.generate_svg("output.svg")
            output_view = mo.md(f"### ✅ Succès !\nFichier généré : **{svg_file}**")
        except Exception as e:
            output_view = mo.callout(f"Erreur : {e}", kind="danger")
    output_view
    return


if __name__ == "__main__":
    app.run()
