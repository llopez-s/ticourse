export type CaptionCue = { start: number; end: number; text: string };

function vttTime(value: string): number {
  const parts = value.split(':').map(Number);
  if ((parts.length !== 2 && parts.length !== 3) || parts.some((part) => !Number.isFinite(part))) {
    return NaN;
  }
  return parts.reduce((seconds, part) => seconds * 60 + part, 0);
}

export function parseVtt(source: string): CaptionCue[] {
  return source
    .replace(/^\uFEFF/, '')
    .replace(/\r/g, '')
    .split(/\n\s*\n/)
    .flatMap((section) => {
      const lines = section.split('\n');
      const timingIndex = lines.findIndex((line) => line.includes('-->'));
      if (timingIndex < 0) return [];
      const [startText, endAndSettings] = lines[timingIndex].trim().split(/\s+-->\s+/);
      const start = vttTime(startText);
      const end = vttTime(endAndSettings?.split(/\s+/)[0] ?? '');
      const text = lines.slice(timingIndex + 1).join('\n').replace(/<[^>]*>/g, '').trim();
      return Number.isFinite(start) && Number.isFinite(end) && end > start && text
        ? [{ start, end, text }]
        : [];
    });
}
