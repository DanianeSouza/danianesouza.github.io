(function(){
  var root=document.documentElement;
  function get(k){try{return localStorage.getItem(k)}catch(e){return null}}
  function set(k,v){try{localStorage.setItem(k,v)}catch(e){}}
  function lang(l){root.dataset.lang=l;root.lang=l;
    document.querySelectorAll('[data-set-lang]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.setLang===l)});set('lang',l)}
  var l=get('lang')||((navigator.language||'pt').slice(0,2)==='pt'?'pt':'en');lang(l);
  document.querySelectorAll('[data-set-lang]').forEach(function(b){b.addEventListener('click',function(){lang(b.dataset.setLang)})});
  var t=get('theme');if(t)root.dataset.theme=t;
  document.getElementById('theme').addEventListener('click',function(){
    var dark=root.dataset.theme?root.dataset.theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches;
    root.dataset.theme=dark?'light':'dark';set('theme',root.dataset.theme)});
})();
(function(){
  /* vídeo: só carrega o YouTube quando a pessoa carrega no botão */
  document.querySelectorAll('[data-video]').forEach(function(btn){
    btn.addEventListener('click',function(){
      var f=document.createElement('iframe');
      f.src='https://www.youtube-nocookie.com/embed/'+btn.dataset.video+'?autoplay=1&rel=0';
      f.title='Vídeo de demonstração';
      f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.allowFullscreen=true;
      btn.replaceChildren(f);btn.style.cursor='default';
    },{once:true});
  });
})();
