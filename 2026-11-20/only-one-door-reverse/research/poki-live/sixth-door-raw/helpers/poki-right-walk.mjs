const stepRightTo = async (target, label, inputName = 'left') => {
  for (let i = 0; i < 14; i++) {
    const state = await fastShot(label + '-walk-' + i);
    const pl = state.players[0];
    if (!pl) throw Error('No player during ' + label);
    if (pl.x >= target - 7) return pl;
    await batch([inputName], Math.min(180, Math.max(30, (target - pl.x) * 2.7)));
  }
  throw Error('Walk did not reach ' + target);
};
const liftAndCross = async (target, label) => {
  await sendKeys('keydown', ['left', 'jump']);
  try {
    for (let i = 0; i < 15; i++) {
      const state = await fastShot(label + '-cross-' + i);
      const pl = state.players[0];
      if (!pl) throw Error('No player during ' + label);
      if (pl.x >= target - 10) break;
      await wait(20);
    }
  } finally {
    await sendKeys('keyup', ['left', 'jump']);
  }
  await wait(700);
  const after = await fastShot(label + '-after');
  if (!after.players.length) throw Error('No player after ' + label);
};
