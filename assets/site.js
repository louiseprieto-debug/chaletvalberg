(function(){
  var body=document.body, KEY='lgf-lang';
  function get(){try{return localStorage.getItem(KEY)}catch(e){return null}}
  function put(v){try{localStorage.setItem(KEY,v)}catch(e){}}
  function setLang(l){
    body.setAttribute('data-lang',l); document.documentElement.setAttribute('lang',l);
    document.querySelectorAll('.lang button').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-set')===l))});
    document.querySelectorAll('img[data-fr]').forEach(function(i){
      if(!i.hasAttribute('data-en')) i.setAttribute('data-en',i.getAttribute('alt')||'');
      i.setAttribute('alt', l==='fr'? i.getAttribute('data-fr') : i.getAttribute('data-en'));
    });
    var t=document.documentElement.getAttribute('data-title-'+l);
    if(t) document.title=t;
  }
  document.querySelectorAll('.lang button').forEach(function(b){
    b.addEventListener('click',function(){var l=b.getAttribute('data-set');put(l);setLang(l)});
  });
  var saved=get(), nav=(navigator.language||'en').toLowerCase();
  setLang(saved||(nav.indexOf('fr')===0?'fr':'en'));

  /* dropdown menus */
  var dds=[].slice.call(document.querySelectorAll('li.dd'));
  function closeAll(except){dds.forEach(function(d){if(d!==except){d.classList.remove('open');d.querySelector('.dd-btn').setAttribute('aria-expanded','false')}})}
  dds.forEach(function(d){
    var b=d.querySelector('.dd-btn');
    b.addEventListener('click',function(e){
      e.stopPropagation();
      var open=!d.classList.contains('open');
      closeAll(d); d.classList.toggle('open',open); b.setAttribute('aria-expanded',String(open));
    });
  });
  document.addEventListener('click',function(){closeAll()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeAll()});

  /* mobile menu */
  var burger=document.getElementById('burger'), menu=document.getElementById('menu');
  if(burger&&menu){
    burger.addEventListener('click',function(){var open=menu.hidden;menu.hidden=!open;burger.setAttribute('aria-expanded',String(open))});
  }
})();
