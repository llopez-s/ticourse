// The approved pilot is opt-in. A published lesson keeps its old render parameters.
export function masterArgs({ clarity, mix }, bedOverride) {
  const bed = bedOverride ?? mix?.bedDb;
  return {
    program: [
      ...(clarity ? ['--clarity'] : []),
      ...(Number.isFinite(bed) ? ['--bed-db', String(bed)] : []),
      ...(Number.isFinite(mix?.duckDb) ? ['--duck-db', String(mix.duckDb)] : []),
    ],
    delivery: clarity ? ['--clarity'] : [],
  };
}

export function imageArgs(profile, draft, clarity) {
  if (clarity && !draft && profile.host === 'youtube') {
    return ['--crf=15', '--x264-preset=fast', '--image-format=png'];
  }
  return [
    `--crf=${draft ? 30 : profile.crf}`,
    `--x264-preset=${draft ? 'veryfast' : profile.x264Preset}`,
    '--image-format=jpeg',
    '--jpeg-quality=92',
  ];
}
