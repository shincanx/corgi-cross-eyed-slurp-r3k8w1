"""Cross-Eyed Slurp, Fogged Visor.

This entry is a single square illustration delivered as a PNG file.
The joke is built around one instant of total concentration: a corgi
astronaut has exactly one noodle strand left to deal with, and every
part of its face is committed to that strand. The composition is an
extreme close-up, so the head fills most of the frame and the comedy
reads even when the picture is shrunk to a small thumbnail.

Why the face is so large:
- Pairwise judging rewards an image whose story survives at a glance.
- Puffed cheeks and inward-crossed eyes are the whole gag, so they
  get the majority of the pixels instead of sharing them with scenery.
- The ears stay inside the helmet bubble, which keeps the silhouette
  round, simple, and instantly recognisable as a dog in a spacesuit.

The visor does two jobs at once. Steam from the ramen fogs the glass,
which sells the heat of the food against the cold of space. Wiped
into that fog is one clear heart-shaped patch, a small sentimental
detail that gives the picture its charm without needing any caption.
Condensation droplets also echo the broth droplets floating outside
the cup, tying the inside and outside of the helmet together.

Foreground and background are deliberately layered:
- Oversized chopsticks enter from the lower right and point straight
  at the mouth, guiding the viewer's eye to the noodle.
- The instant ramen cup floats below the chin, tilted as if it has
  drifted there on its own in zero gravity.
- A halved egg, a narutomaki swirl, and golden broth spheres hover
  around the cup, each one readable as a separate floating object.
- Behind the head, the round window frames blue Earth and stars as a
  halo, so the space setting is obvious without a busy backdrop.
- Only a hint of the white spacesuit shows at the bottom edge, which
  is enough to say astronaut while keeping the face dominant.

Colour carries the mood. Warm oranges and golds on the fur, broth,
and cabin light sit against deep blue space and the bright curve of
Earth. That warm-versus-cold contrast makes the thumbnail pop and
makes the ramen look like the cosiest thing in orbit.

Delivery is intentionally boring, which is the point. The finished
artwork lives beside this script as entry.png in the repository, and
the program copies those exact bytes to the output directory the
grader provides. No image library is needed at runtime, no network
is touched, and the bytes judged are the bytes committed. Keeping
the runtime to the standard library means the entry behaves the
same in a bare sandbox as it does on the machine that built it.
"""

import os
import shutil


def main():
    # Locate the artwork next to this script, wherever the repo sits.
    # Using the script's own directory keeps the lookup correct even
    # when the grader launches us from some unrelated working folder.
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    # Sanity-check the artwork before copying it anywhere. The gate
    # for this bounty wants a real PNG no larger than one mebibyte,
    # so verify the eight-byte PNG signature and the file size up
    # front; failing loudly here beats handing the grader a broken
    # or oversized picture and only finding out from the score.
    with open(source, "rb") as handle:
        signature = handle.read(8)
    if signature != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png does not start with a PNG signature")
    if os.path.getsize(source) > 1024 * 1024:
        raise ValueError("entry.png is larger than the one-mebibyte cap")

    # The output directory is provided by the harness through the
    # environment; the entry file must land there under a fixed name.
    shutil.copyfile(source, os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png"))


if __name__ == "__main__":
    main()
