<script>
  import { waterCanvas, reflect } from './water.js';

  // Model two circular arrays of nozzles around a high central plume.
  // z is depth towards the viewer. Each stream lands on the same water plane.
  function spray(canvas) {
    const layer = document.createElement('canvas');
    const ctx = layer.getContext('2d');
    if (!ctx) return;
    const streams = [];
    const random = () => Math.random() - 0.5;
    function ring(count, radius, reach, apex) {
      const start = Math.random() * Math.PI;
      for (let i = 0; i < count; i++) {
        const angle = start + i * 2 * Math.PI / count;
        const h = apex * (1 + random() * 0.09);
        const x = Math.cos(angle), z = Math.sin(angle);
        const flight = Math.sqrt(h) / 10;
        const drops = Array.from({ length: 68 }, () => {
          const spread = Math.random() ** 3;
          return {
            phase: Math.random(), dx: random() * (4 + 38 * spread),
            dh: h * random() * (0.04 + 0.32 * spread), size: 0.4 + Math.random() * 1.1,
          };
        });
        streams.push({ radius, reach, h, x, z, flight, drops });
      }
    }
    ring(5, 2, 17, 200);
    ring(8, 7, 62, 126);
    ring(12, 10, 106, 73);
    streams.sort((a, b) => a.z - b.z);

    const line = 390 * 0.67;
    // Sunlit mist hangs close to the turbulent surface.
    const mist = ctx.createRadialGradient(0, 0, 0, 0, 0, 122);
    mist.addColorStop(0, 'rgba(255, 250, 225, 0.68)');
    mist.addColorStop(0.7, 'rgba(255, 242, 208, 0.17)');
    mist.addColorStop(1, 'rgba(255, 242, 208, 0)');

    function draw(target, time) {
      const { width, height } = canvas;
      if (layer.width !== width || layer.height !== height) {
        layer.width = width;
        layer.height = height;
        ctx.setTransform(width / 300, 0, 0, height / 390, width / 2, height * 0.67);
        ctx.lineCap = 'round';
      }
      ctx.clearRect(-150, -line, 300, 390);

      for (const { radius, reach, h, x, z, flight, drops } of streams) {
        // A low viewing angle foreshortens the ring into an ellipse.
        const base = radius * z * 0.16;
        const depth = (reach - radius) * z * 0.16;
        const dx = (reach - radius) * x;
        const first = radius * x;
        ctx.beginPath();
        ctx.moveTo(first, base);
        ctx.quadraticCurveTo(first + dx / 4, base - h + depth / 4, first + dx / 2, base - h + depth / 2);
        ctx.lineWidth = 3;
        ctx.strokeStyle = 'rgba(48, 71, 73, 0.14)';
        ctx.stroke();
        ctx.lineWidth = 1.65;
        ctx.strokeStyle = 'rgba(255, 243, 210, 0.56)';
        ctx.stroke();

        // The streams break up as they crest. A short exposure stretches
        // falling drops along the tangent, with pinpoint glints at the apex.
        ctx.beginPath();
        for (const { phase, dx: drift, dh, size } of drops) {
          const t = (phase + time / flight) % 1;
          const u = first + dx * t + drift * t * t;
          const v = base + depth * t - 4 * (h + dh) * t * (1 - t);
          const exposure = size * 0.007 / flight;
          ctx.moveTo(u, v);
          ctx.lineTo(u + dx * exposure, v + (depth + 4 * (h + dh) * (2 * t - 1)) * exposure);
        }
        ctx.lineWidth = 1.55 + z * 0.42;
        ctx.strokeStyle = x < 0 ? 'rgba(255, 251, 224, 0.79)' : 'rgba(247, 252, 255, 0.71)';
        ctx.stroke();
      }

      reflect(target, layer, time, 0.67, Math.round(height * 0.67));

      ctx.save();
      ctx.scale(1, 0.15);
      ctx.fillStyle = mist;
      ctx.fillRect(-122, -122, 244, 244);
      ctx.restore();

      // Broken bright rings and a low cloud of spray at each impact.
      ctx.lineWidth = 1.25;
      for (const { reach, x, z, drops } of streams) {
        const u = x * reach, v = z * reach * 0.16;
        const age = (time * 0.74 + drops[0].phase) % 1;
        const r = 6 + age * 32;
        ctx.strokeStyle = `rgba(255, 237, 189, ${0.85 * (1 - age)})`;
        ctx.beginPath();
        ctx.ellipse(u, v, r, r * 0.16, 0, 0, Math.PI * 2);
        ctx.stroke();
        ctx.beginPath();
        for (const { phase, dx, size } of drops) {
          const t = (time * 3.6 + phase) % 1;
          const px = u + dx * (1 + t), py = v - size * 28 * t * (1 - t);
          ctx.moveTo(px, py);
          ctx.lineTo(px + 1, py + t);
        }
        ctx.strokeStyle = 'rgba(255, 248, 224, 0.58)';
        ctx.stroke();
      }
      target.drawImage(layer, 0, 0);
    }
    return waterCanvas(canvas, draw);
  }
</script>

<canvas {@attach spray} aria-hidden="true"></canvas>

<style>
  canvas {
    display: block; width: 100%; height: 100%;
    mask-image: linear-gradient(black 74%, transparent);
  }
</style>
