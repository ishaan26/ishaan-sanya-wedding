// The painted scenes, cut into layers. r = [x, y, width, height] on the 1080 x 1920 drawing, d = how far the layer stands
// from the viewer. Both come from the original 3D scenes, so the layers line up and near things pass faster than far ones.
export const EYE = [540, 1010]; // the point the camera walks towards

export const HAZE = [-2260, -340, 5600, 2700]; // where haze.webp lies on the drawing, once the walk is over

const wide = [-180, -610, 1440, 2376];
// row = carries on to both sides, mirrored, on wide screens.
export const court = {
  from: -5, to: 4.4, end: 10, // how far the camera has walked: doors closed, varmalas still on the chairs, last picture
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
