if (state === 'start') {
  release(); capture('entry'); mark('gap-fifth-jump-probe');
}
if (state === 'gap-fifth-jump-probe') {
  send('left', false); send('right', false); send('jump', stateAge() < 250);
  if (stateAge() > 1200) {
    release(); capture('jump-result'); stop = true;
  }
}
