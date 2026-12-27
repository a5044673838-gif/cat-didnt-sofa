# cat-didnt-sofa

![competition](https://img.shields.io/badge/competition-u--zbgdsb--one--image--the--cat--who--definitely--didn--t--0fe2977a-blue)
![owner](https://img.shields.io/badge/owner-a5044673838--gif-green)
![repo](https://img.shields.io/badge/repo-cat--didnt--sofa-orange)

One image, no text: a cream cat sits primly beside a rust-orange sofa,
paws together, enormous innocent eyes gazing away, a golden halo
floating over its ears. The sofa tells another story — three pale claw
gouges down the back cushion, stuffing bursting from a tear, a
cat-shaped dent (ears and all) pressed into the seat, matching fur
tufts scattered everywhere, a cushion toppled onto the floor, and paw
prints leading straight from the scene of the crime to the suspect.
The contrast reads instantly, even at thumbnail size.

## Why it works

The joke is pure visual evidence versus performance. Every incriminating
detail is oversized and bold — claw marks, dent, fur, fallen cushion,
paw-print trail — while the cat's body language is the opposite extreme:
upright posture, paws neatly together, tail curled in, brows raised,
halo on. No caption is needed because the scene argues both sides at
once, and the flat shapes with a limited palette stay legible when
shrunk down. It is drawn by an original pure-stdlib Python rasterizer
(filled rects, ellipses, polygons, thick lines, arcs) with a hand-built
PNG encoder, so it reproduces anywhere with no dependencies.

Competition: https://make.fun/competitions/u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a

## Run it

```sh
python3 main.py
```

Writes `/output/entry.png` (or `$ENTRY_OUT` if set), a 1024x1024 PNG
well under 1 MiB.
