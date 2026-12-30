export function fit(points, seeds, stride = 1) {
  if (!Number.isInteger(stride) || stride < 1 || !points.length || !seeds.length)
    throw new RangeError("expected nonempty inputs and a positive stride");
  const samples = Array.from(points).filter((_, i) => i % stride === 0);
  const centers = Array.from(seeds);
  if (![...samples, ...centers].every(Number.isFinite)) throw new TypeError("nonfinite data");
  for (let round = 0; round < 100; round++) {
    const labels = samples.map(p => centers.reduce((best, c, j) =>
      Math.abs(p - c) < Math.abs(p - centers[best]) ? j : best, 0));
    const sums = centers.map(() => 0);
    const counts = centers.map(() => 0);
    labels.forEach((label, i) => { sums[label] += samples[i]; counts[label]++; });
    let changed = false;
    for (let i = 0; i < centers.length; i++) {
      if (!counts[i]) continue;
      const mean = sums[i] / counts[i];
      if (mean !== centers[i]) changed = true;
      centers[i] = mean;
    }
    if (!changed) return { centers, labels };
  }
  throw new Error("iteration limit");
}
