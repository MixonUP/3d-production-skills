"""Build a horizontal strip of native-resolution crops from display-referred stills."""
import argparse
import struct
from pathlib import Path

from PIL import Image, PngImagePlugin


def read_crop(path, box):
    with Image.open(path) as frame:
        if frame.format not in {"PNG", "JPEG"} or frame.mode not in {"RGB", "RGBA"}:
            raise ValueError(f"{path.name}: use an 8-bit RGB viewing export (PNG or JPEG)")
        if getattr(frame, "n_frames", 1) != 1 or frame.getexif().get(274, 1) != 1:
            raise ValueError(f"{path.name}: export a single frame with its orientation applied")
        if frame.format == "PNG":
            # Pillow exposes some 16-bit RGB PNGs as RGB after downconversion.
            with path.open("rb") as stream:
                stream.seek(24)
                if stream.read(1) != bytes([8]):
                    raise ValueError(f"{path.name}: expected an 8-bit PNG")
        elif getattr(frame, "bits", 8) != 8:
            raise ValueError(f"{path.name}: expected an 8-bit JPEG")
        if box[2] > frame.width or box[3] > frame.height:
            raise ValueError(f"{path.name}: box exceeds the {frame.width} x {frame.height} frame")
        if frame.mode == "RGBA" and frame.getchannel("A").getextrema() != (255, 255):
            raise ValueError(f"{path.name}: composite alpha over the intended background first")
        if "transparency" in frame.info:
            raise ValueError(f"{path.name}: flatten the PNG transparency before comparison")
        profile = tuple(frame.info.get(k) for k in ("icc_profile", "srgb", "gamma", "chromaticity"))
        return frame.size, profile, frame.crop(box).convert("RGB")


def save_strip(image, path, profile):
    icc, srgb, gamma, chromaticity = profile
    chunks = PngImagePlugin.PngInfo()
    if srgb is not None and not icc:
        chunks.add(b"sRGB", bytes([srgb]))
    if gamma is not None:
        chunks.add(b"gAMA", struct.pack(">I", round(100000 * gamma)))
    if chromaticity is not None:
        chunks.add(b"cHRM", struct.pack(">8I", *(round(100000 * v) for v in chromaticity)))
    # Exclusive creation keeps an earlier proof intact, including concurrent invocations.
    with path.open("xb") as target:
        try:
            image.save(target, format="PNG", icc_profile=icc, pnginfo=chunks)
        except Exception:
            target.close()
            path.unlink(missing_ok=True)
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--box", nargs=4, type=int, required=True, metavar=("X", "Y", "W", "H"))
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("frames", nargs="+", type=Path, help="frames in desired left-to-right order")
    args = parser.parse_args()
    x, y, w, h = args.box
    if min(x, y) < 0 or min(w, h) <= 0 or args.output.suffix.lower() != ".png":
        parser.error("use nonnegative X/Y, positive W/H and a new .png output path")
    if len(args.frames) < 2:
        parser.error("provide at least two frames to compare")
    baseline = None
    try:
        canvas = Image.new("RGB", (w * len(args.frames), h))
        for index, path in enumerate(args.frames):
            size, profile, crop = read_crop(path, (x, y, x + w, y + h))
            if baseline is None:
                baseline = (size, profile)
            elif baseline != (size, profile):
                raise ValueError(f"{path.name}: frame dimensions or color metadata differ")
            canvas.paste(crop, (w * index, 0))
        save_strip(canvas, args.output, profile)
    except (ValueError, OSError) as exc:
        parser.exit(2, f"{exc}\n")
    for index, path in enumerate(args.frames, 1):
        print(f"{index}: {path.name}")
    print(f"{args.output} ({canvas.width} x {canvas.height})")


if __name__ == "__main__":
    main()
