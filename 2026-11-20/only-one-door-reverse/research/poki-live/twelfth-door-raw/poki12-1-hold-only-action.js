if (state === 'start' && pl && pl.w < 20) {
  mark('jump-only-start'); send('jump', true);
}
if (state === 'jump-only-start' && count - arrivalFrame >= 30) {
  release(); mark('jump-only-release');
}
if (state === 'jump-only-release' && (count - arrivalFrame >= 60 || !pl)) {
  mark('jump-only-ended'); stop = true;
}
