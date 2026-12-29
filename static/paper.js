// "Unfold everything", a story opened from a link, and Emkay's blink
const folds = [...document.querySelectorAll('.fold')], all = document.getElementById('all');
if (all && folds.length) {
  all.hidden = false;
  const name = () => { all.textContent = folds.every(f => f.open) ? 'Fold everything up' : 'Unfold everything'; };
  all.addEventListener('click', () => { const open = !folds.every(f => f.open); folds.forEach(f => { f.open = open; }); name(); });
  folds.forEach(f => f.addEventListener('toggle', name));
}
const live=document.querySelector('.live'),rest=live.innerHTML,blink="<rect width=\"200\" height=\"200\" rx=\"37.5\" fill=\"#000\"/><path d=\"M40.8 84L88.8 84\" fill=\"none\" stroke=\"#ffffff\" stroke-width=\"11.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M111.19999999999999 84L159.2 84\" fill=\"none\" stroke=\"#ffffff\" stroke-width=\"11.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M72.65 137.5Q100 176.5 127.35 137.5\" fill=\"none\" stroke=\"#ffffff\" stroke-width=\"11.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>";
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setInterval(()=>{live.innerHTML=blink;setTimeout(()=>live.innerHTML=rest,140)},4200);
