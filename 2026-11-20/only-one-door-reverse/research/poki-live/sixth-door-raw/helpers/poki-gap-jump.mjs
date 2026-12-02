const gapJump = async (inputName, edge, label) => {
  await sendKeys('keydown', [inputName, 'jump']);
  let prior = -Infinity;
  try {
    for (let i = 0; i < 12; i++) {
      const state = await fastShot(label + '-flight-' + i);
      const pl = state.players[0];
      if (!pl) throw Error('No player during ' + label);
      if (pl.x >= edge || (pl.x < prior && pl.x > edge - 12)) break;
      prior = pl.x;
      await wait(25);
    }
  } finally {
    await sendKeys('keyup', [inputName, 'jump']);
  }
  await wait(400);
  const after = await fastShot(label + '-land');
  if (!after.players.length) throw Error('No player after ' + label);
};
