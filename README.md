# The unrolled strips of sheetvote, to look at in the browser

https://samvsnvsn.github.io/sheetvote/

`index.html` shows one strip of picture tiles for every scroll in `strips.json`. In each folder: `LEVEL/COLUMN_ROW.avif` (level 0 is the finest, 34.6 or 37.4 µm a pixel, `um` in `meta.json`; each further one is half as fine), `meta.json` (size, where each winding begins) and `place.bin` (where every 40th pixel lies in the scan: slice, y, x as 16-bit integers, -1 for nothing).

The program is MIT, like [sheetvote](https://github.com/samvsnvsn/sheetvote). The pictures are made from the open data of the Vesuvius Challenge (scans by EduceLab and the Vesuvius Challenge team) and are, like the scans, CC BY-NC 4.0.
