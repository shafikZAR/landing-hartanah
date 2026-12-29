/* Popup details projek. Klik "Tanya projek ini" -> details dulu, baru WhatsApp. Tanpa JS, butang terus ke WhatsApp. */
(function(){
var css=document.createElement('style');
css.textContent='#pj{border:0;padding:0;border-radius:1em;width:min(34em,94vw);max-width:94vw;max-height:90vh;background:#fff;color:#1b1a17;line-height:1.5;overflow:hidden}#pj[open]{display:flex;flex-direction:column}#pj::backdrop{background:#000b}#pj .sc{overflow-y:auto;overscroll-behavior:contain;min-height:0}#pj img{display:block;width:100%;height:auto}#pj .b{padding:1em 1.25em}#pj h2{margin:0;font-size:1.35em;line-height:1.25}#pj h3{margin:1em 0 .25em;font-size:1em}#pj .l{color:#5f5a50;font-size:.9em}#pj .h{font-size:1.6em;font-weight:700;color:#a87910;margin-top:.25em}#pj table{width:100%;min-width:0;border-collapse:collapse;font-size:.95em;margin-top:.75em}#pj td{padding:.45em 0;border-bottom:1px solid #e8e3d8;vertical-align:top}#pj td:first-child{color:#6d675b;width:42%}#pj ul{margin:0;padding-left:1.2em}#pj .f{padding:.75em 1.25em 1em;border-top:1px solid #e8e3d8}#pj .wa{display:flex;justify-content:center;align-items:center;min-height:3em;border-radius:.75em;background:#1fa855;color:#fff;font-weight:700;text-decoration:none}#pj .x{position:absolute;top:.5em;right:.5em;width:2.2em;height:2.2em;border:0;border-radius:50%;background:#000a;color:#fff;font:inherit;cursor:pointer;z-index:1}#pj .n{font-size:.75em;color:#6d675b;margin:.75em 0 0}';
document.head.appendChild(css);
var d=document.createElement('dialog');d.id='pj';
d.innerHTML='<button class="x" type="button" aria-label="Tutup">✕</button><div class="sc"><img alt=""><div class="b"></div></div><div class="f"><a class="wa">Tanya Projek Ini</a></div>';
document.body.appendChild(d);
function el(t,x){var e=document.createElement(t);if(x)e.textContent=x;return e}
document.addEventListener('click',function(ev){
 var a=ev.target.closest('.card a.btn');if(!a||!d.showModal)return;
 var c=a.closest('.card'),info=c.querySelector('.pj-info');if(!info)return;
 ev.preventDefault();
 var im=c.querySelector('img'),out=d.querySelector('img'),b=d.querySelector('.b');
 out.src=im.src;out.alt=im.alt;b.textContent='';
 b.append(el('h2',c.querySelector('h3').textContent));
 var l=el('div',c.querySelector('.loc span').textContent);l.className='l';b.append(l);
 var h=el('div','Dari '+c.querySelector('.pr b').textContent);h.className='h';b.append(h);
 Array.prototype.forEach.call(info.children,function(x){b.append(x.cloneNode(true))});
 var n=el('p','*Ansuran anggaran (pinjaman 100%, 3.8%, 35 tahun). Harga dan spesifikasi tertakluk kepada perubahan oleh pemaju.');n.className='n';b.append(n);
 d.querySelector('.wa').href=a.href;
 /* laman guna lebar 1200px di phone, jadi besarkan tulisan popup ikut skala */
 d.style.fontSize=16*(screen.width<700?Math.max(1,innerWidth/screen.width):1)+'px';
 d.showModal();d.querySelector('.sc').scrollTop=0;
});
d.querySelector('.x').addEventListener('click',function(){d.close()});
d.addEventListener('click',function(e){if(e.target===d)d.close()});
})();
