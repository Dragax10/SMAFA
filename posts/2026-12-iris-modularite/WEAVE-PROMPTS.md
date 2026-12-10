# IRIS — « L'assistance tourne autour de vous » — Prompts Weave

Format final : LinkedIn portrait 1080×1350. Option 3 : le client au centre règle ses orbites (auto, voyage, santé) dans l'anneau du budget.
Les orbites et l'anneau sont dessinés dans Figma (vectoriels, modifiables). Weave fournit le personnage et les objets, **sans fond**.

## 0. Verrou de style (à coller à la fin de chaque prompt objet)
> glossy translucent blue glass-like plastic, colour palette strictly #0075BC, #005E94, #69ACDF with polished chrome accents, soft studio lighting, subtle iridescent reflections, clean premium 3D render, isolated on a pure white background, no text, no logo, no shadow on the floor

Astuce : ajoutez l'image du mètre ruban (`tailor/weave/segment-1-raw.png`) comme **référence de style** pour garder la même matière.

## 1. Personnage — version femme (ratio 4:5)
> Photorealistic portrait of a Moroccan woman around 35 years old, warm genuine smile, confident and relaxed, modern urban Casablanca style, smart-casual outfit in white and navy blue tones, shot from mid-thigh up, standing centered facing the camera, her right hand raised at shoulder height with the palm slightly open and fingertips extended to the side as if gently adjusting something floating in the air next to her, left arm relaxed, soft natural studio lighting, high-end commercial photography, sharp focus, isolated on a pure white background, empty space around her for graphic elements

## 2. Personnage — version homme (même pose, ratio 4:5)
> Photorealistic portrait of a Moroccan man around 38 years old, warm genuine smile, confident and relaxed, modern urban Casablanca style, open-collar light shirt with a navy blue blazer, no tie, shot from mid-thigh up, standing centered facing the camera, his right hand raised at shoulder height with the palm slightly open and fingertips extended to the side as if gently adjusting something floating in the air next to him, left arm relaxed, soft natural studio lighting, high-end commercial photography, sharp focus, isolated on a pure white background, empty space around him for graphic elements

Pour garder la même pose : générez la femme d'abord, puis utilisez-la comme **référence de pose** pour l'homme.

## 3. Objets d'assistance (ratio 1:1, un par image)
- **Auto** : `A compact modern city car, smooth rounded stylized shape, three-quarter front view, slightly tilted as if floating,` + verrou de style
- **Voyage** : `A small cabin suitcase with a chrome handle and wheels, three-quarter view, slightly tilted as if floating,` + verrou de style
- **Santé** : `A soft rounded heart shape with a small embossed medical cross in the centre, three-quarter view, slightly tilted as if floating,` + verrou de style

## 4. Budget (ratio 1:1)
> A single thick coin seen at a three-quarter angle, with fine graduation marks engraved around its rim like a precision dial, no currency symbol, + verrou de style

## Négatif (si Weave le propose)
> text, letters, logo, watermark, extra fingers, deformed hands, cluttered background, floor shadow, cartoon, low resolution

## Réglages
- Résolution maximale / upscale x2 avant export.
- Export PNG. Pas besoin de détourer : je m'occupe du fond.
- Générez 3 à 4 variantes du personnage et gardez celle dont la main est la plus naturelle.

## 5. Voyage — valise ouverte (ratio 1:1)
Références à joindre : `assets/suitcase-raw.png` (même objet) + `assets/car-raw.png` (même matière).
> The same cabin suitcase as the reference image, now lying on its back and wide open, the lid hinged open upward at about 100 degrees, three-quarter top view, slightly tilted as if floating. The whole object, including the inside of the shell and the inside of the lid, is made of the same glossy translucent blue glass-like plastic as the references, with a soft inner glow; the interior is empty and smooth, no fabric lining, no straps, no pockets; polished chrome handle, corners and spinner wheels, + verrou de style

Négatif : fabric, lining, straps, zipper pockets, matte plastic, realistic leather, clothes inside
