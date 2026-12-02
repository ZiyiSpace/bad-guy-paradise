if (state === 'start' && pl && pl.w < 20) {
  mark('hold-jump-and-right');
  send('right', true); send('jump', true);
}
if (state === 'hold-jump-and-right' && stateAge() > 550) {
  release(); mark('released-in-air');
}
if (state === 'released-in-air' && (stateAge() > 1300 || !pl)) {
  mark('hold-probe-ended'); stop = true;
}
