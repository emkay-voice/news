// The switch that opens the deeper layers, and Emkay's blink
{
const b=[1,2,3].map(i=>document.getElementById('d'+i)),K='loud-depth';
const set=(n,save)=>{b.forEach((e,i)=>e.setAttribute('aria-pressed',i+1===n));document.querySelectorAll('.how').forEach(d=>d.open=n>1);document.querySelectorAll('.hood').forEach(d=>d.open=n>2);if(save)try{localStorage.setItem(K,n)}catch{}};
b.forEach((e,i)=>e.addEventListener('click',()=>set(i+1,true)));
let n=1;try{n=+localStorage.getItem(K)||1}catch{}if(n>1)set(n);
const live=document.querySelector('.live'),rest=live.innerHTML,blink="<rect width=\"200\" height=\"200\" rx=\"37.5\" fill=\"#000\"/><path d=\"M40.8 84L88.8 84\" fill=\"none\" stroke=\"#ffffff\" stroke-width=\"11.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M111.19999999999999 84L159.2 84\" fill=\"none\" stroke=\"#ffffff\" stroke-width=\"11.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/><path d=\"M72.65 137.5Q100 176.5 127.35 137.5\" fill=\"none\" stroke=\"#ffffff\" stroke-width=\"11.7\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>";
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setInterval(()=>{live.innerHTML=blink;setTimeout(()=>live.innerHTML=rest,140)},4200);
}
