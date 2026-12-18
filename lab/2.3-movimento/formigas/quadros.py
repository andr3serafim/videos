"""Prompts dos 15 quadros do Short das formigas, montados pelo modelo travado da bíblia visual (D37).
Uso: python quadros.py  -> imprime o JSON de requests para o DaVinci (generate_image_batch)."""
import json

FIG = ("A tiny simple neutral human figure (faceless, no hair, no clothing details, plain light-grey body) "
       "is in the scene for scale, with a small map-pin 'you are here' marker floating above its head. ")
ANT = ("Every ant is anatomically accurate: small brown worker ant with three body parts (head, thorax, gaster), "
       "a thin waist with a single node, exactly six legs all attached to the thorax, elbowed antennae, "
       "small dark eyes, no cartoon eyes, no face. ")
STYLE = ("No yellow anywhere in the image. "
         "STYLE 'ink over realistic light': every form keeps crisp black ink contour lines and cross-hatching, "
         "but materials and light are rendered believably underneath: real depth, volumetric light shafts, "
         "strong atmospheric perspective and shallow depth of field. Muted palette: ink black, off-white, "
         "cold blues and greys, with the wood and ants in desaturated browns. Paper texture still faintly visible "
         "in the highlights. It must read as a premium illustrated film frame, never as a photograph. "
         "Sun and light in neutral white tones. No text, no letters, no labels. Original composition, "
         "no reference to famous artworks, logos or recognizable people. No blood, no gore.")

CENAS = [
    (False, "Extreme low macro view right at the surface of a wooden kitchen table, eye level with ants. In the sharp foreground lies one clearly dead ant on its back, belly up, its six legs curled up toward the body, lifeless. In the blurred background another ant approaches across the wood grain. A home interior softly out of focus behind, soft window light."),
    (False, "Macro close-up on the wooden table: a worker ant grips with its mandibles the dead body of another ant, which lies on its back with legs curled up, and starts to drag it."),
    (True, "Shrunk-down scale on the wooden kitchen table: the wood grain is a vast landscape of ridges, crumbs like boulders. The tiny figure stands on the table while a giant ant walks right past it, towering over it."),
    (True, "The tiny figure stands among several giant ants on the table landscape. The air is hazy with faint drifting wisps rendered as soft ink washes, many depth layers, light shafts from a distant window."),
    (True, "Extreme close-up of an ant's head in three-quarter view, its two elbowed antennae raised and tapping the air, fine sensory hairs on the antennae visible. The tiny figure stands on the table in front of the head, looking up."),
    (False, "A living worker ant walking toward the camera across the wood, low angle, alert posture, antennae forward, soft rim light around its body."),
    (True, "A clearly dead ant lying on its back on the wood, belly up, six legs curled up toward the body, still and quiet, soft light. The tiny figure stands next to it, looking at it."),
    (False, "A single worker ant carrying in its mandibles the lifeless body of a dead ant (legs curled up, limp) across the wooden table, side view, deep background."),
    (True, "At ant scale, near the small entrance of an ant nest in a crack at the base of a wall: a small pile of colony refuse made of tiny dry ant bodies, seed husks and crumbs. The tiny figure stands on top of a crumb, observing. Low angle."),
    (False, "Kitchen floor tiles at ground level: a dead cockroach lying on its back, legs up, intact and dry, in the middle distance; deep shadow under the cabinet; the first few ants appearing from the edge of the frame."),
    (False, "A corner of a kitchen counter at ant scale: a small glistening drop of sugar syrup; a single scout ant arriving at it, antennae touching the drop."),
    (True, "The scout ant walks back across the kitchen floor tiles toward a dark crack at the base of the wall far in the distance (the nest entrance), deep perspective. The tiny figure watches from on top of a sugar crystal."),
    (False, "A long line of ants marching single file across the kitchen floor tiles, coming from a dark crack at the base of the wall in the distance toward the viewer, strong deep perspective, the line gently curving."),
    (True, "Dozens of ants gathered around a drop of sugar syrup and a dead cockroach on the kitchen floor, wide low view, busy but readable, ants in many poses. The tiny figure stands at the edge for scale."),
    (False, "Back on the wooden kitchen table, low macro view: a worker ant carries the lifeless body of a dead ant (legs curled up) away into the distance across the wood grain, the same table and soft window light as an opening shot, quiet ending."),
]

REFS = ["dc4f7091-e2b9-4d41-99ef-804dca0d0306", "e821ff69-d409-48df-83ff-c6f12622e20e"]

if __name__ == "__main__":
    reqs = [{"index": 101 + i, "model": "NANO_BANANA_3", "aspect_ratio": "9:16", "resolution": "2K",
             "reference_images": REFS, "prompt": c + " " + (FIG if f else "") + ANT + STYLE}
            for i, (f, c) in enumerate(CENAS)]
    print(json.dumps(reqs, ensure_ascii=False))
