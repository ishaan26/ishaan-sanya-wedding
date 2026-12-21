// The painted scenes, cut into layers. r = [x, y, width, height] on the 1080 x 1920 drawing, d = how far the layer stands
// from the viewer. Both come from the original 3D scenes, so the layers line up and near things pass faster than far ones.
export const EYE = [540, 1010]; // the point the camera walks towards

const wide = [-180, -610, 1440, 2376];
// top = how much of the picture's top to leave off, in %. row = carries on to both sides, mirrored, on wide screens.
export const salon = {
  dir: 'cocktail', from: -5, to: 5,
  layers: [
    { n: 'sky', r: [-180, -610, 1440, 3140], d: 36 },
    { n: 'floor', r: [-180, 1113, 1440, 1417], d: 36, top: 26.6, row: true }, // its first part is already in the sky picture
    { n: 'bell0', r: [407, -780, 267, 1060], d: 32.4 },
    { n: 'tab', r: [82, 1172, 915, 416], d: 31.4 },
    { n: 'pots', r: [14, 1513, 1086, 246], d: 24.6 },
    { n: 'gate', r: wide, d: 24.4, row: true },
    { n: 'rings', r: [338, 1178, 403, 644], d: 23.75 },
    { n: 'gl0', r: [382, 1134, 184, 184], d: 23.7, twinkle: 0 },
    { n: 'gl1', r: [550, 1140, 148, 148], d: 23.7, twinkle: 1.3 },
  ],
};
export const court = {
  dir: 'wedding', from: -5, to: 4.4,
  layers: [
    { n: 'floor', r: [-180, 1113, 1440, 1417], d: 35.4, row: true },
    { n: 't1', r: [-180, 589, 1440, 902], d: 35.4, row: true },
    { n: 'lot2', r: [-180, 902, 1440, 557], d: 35, row: true },
    { n: 'lot1', r: [-160, 955, 1400, 613], d: 31, row: true },
    { n: 'mandap', r: [198, 867, 686, 824], d: 27.6 },
    { n: 'bell0', r: [421, -730, 238, 989], d: 25 },
    { n: 'gate', r: wide, d: 24.4, row: true },
    { n: 'toran', r: [88, 219, 910, 626], d: 23.8 },
    { n: 'roses', r: [-139, -185, 1371, 1591], d: 23.4, row: true },
  ],
};
