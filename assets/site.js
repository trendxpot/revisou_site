(function(){
  'use strict';
  var d=document;
  function $(s,c){return (c||d).querySelector(s)}
  function $$(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))}
  function norm(s){return s.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase()}
  function ic(n){return '<svg aria-hidden="true"><use href="/assets/icones.svg#'+n+'"/></svg>'}
  function el(t,c,x){var e=d.createElement(t);e.className=c;if(x!=null)e.textContent=x;return e}

  /* Menu do celular */
  var mb=$('.t-menu'),mp=$('#t-painel');
  if(mb&&mp){
    var abre=function(v){
      mp.hidden=!v;
      mb.setAttribute('aria-expanded',v);
      mb.setAttribute('aria-label',v?'Fechar menu':'Abrir menu');
      mb.innerHTML=ic(v?'x':'menu');
    };
    mb.addEventListener('click',function(e){e.stopPropagation();abre(mp.hidden)});
    d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!mp.hidden){abre(false);mb.focus()}});
    d.addEventListener('click',function(e){if(!mp.hidden&&(!e.target.closest('.t-topo')||e.target.closest('#t-painel a')))abre(false)});
  }

  /* Busca e filtros das matérias */
  var busca=$('#busca');
  if(busca){
    var itens=$$('.grade li'),grupo='todas',vazio=$('.vazio'),botoes=$$('.filtros button');
    var aplica=function(){
      var q=norm(busca.value.trim()),n=0;
      itens.forEach(function(li){
        var v=(grupo==='todas'||li.dataset.g===grupo)&&(!q||li.nome.indexOf(q)>-1);
        li.hidden=!v;
        if(v)n++;
      });
      vazio.hidden=n>0;
      $('#resultado').textContent=n+(n===1?' matéria':' matérias');
    };
    itens.forEach(function(li){li.nome=norm(li.dataset.n)});
    busca.addEventListener('input',aplica);
    botoes.forEach(function(b){b.addEventListener('click',function(){
      grupo=b.dataset.g;
      botoes.forEach(function(o){o.setAttribute('aria-pressed',o===b)});
      aplica();
    })});
    d.addEventListener('keydown',function(e){if(e.key==='/'&&d.activeElement!==busca){e.preventDefault();busca.focus()}});
    if(busca.value)aplica();
  }

  /* Cards para experimentar */
  $$('.deck').forEach(function(deck){
    function le(c){return $$('.qa>div',c).map(function(x){return {f:$('dt',x).textContent,b:$('dd',x).textContent}})}
    var cards=le(deck),dica=deck.dataset.dica||'Tente responder de memória antes de conferir.';
    var meio=$('.deck-meio',deck),conta=$('.conta',deck),barra=$('.barra i',deck);
    var N=cards.length,total=deck.dataset.total,i=0,fase='p',volta=null,fora=[];

    function pinta(foco){
      var cx=el('div','deck-meio entra'),alvo;
      conta.textContent=Math.min(i+1,N)+' de '+N;
      barra.style.transform='scaleX('+(fase==='f'?1:(i+1)/N)+')';
      deck.classList.toggle('fim',fase==='f');
      if(fase==='p'){
        alvo=el('p','perg'+(cards[i].f.length>70?' longa':''),cards[i].f);
        var b=el('button','bt');
        b.type='button';
        b.innerHTML=ic('eye')+'Mostrar resposta';
        b.addEventListener('click',vira);
        cx.append(el('span','selo','PERGUNTA'),alvo,el('p','dica',dica),b);
      }else if(fase==='r'){
        alvo=el('p','resp'+(cards[i].b.length>110?' longa':''),cards[i].b);
        var ns=el('div','notas');
        [['x','Errei'],['minus','Difícil'],['check','Acertei']].forEach(function(n,k){
          var bn=el('button','nota n'+(k+1));
          bn.type='button';
          bn.innerHTML='<span>'+ic(n[0])+'</span>'+n[1];
          bn.addEventListener('click',passa);
          ns.append(bn);
        });
        cx.append(el('p','antes',cards[i].f),el('span','selo','RESPOSTA'),alvo,el('p','como','Como foi sua resposta?'),ns);
      }else{
        var ok=el('span','ok'),lj=$('.noite .lojas').cloneNode(true);
        ok.innerHTML=ic('circle-check');
        lj.style.justifyContent='center';
        alvo=el('p','final-t');
        if(total)alvo.append('Você viu '+N+' de '+total+' cards.',d.createElement('br'));
        alvo.append(el('span','deg','Continue no app.'));
        cx.append(ok,alvo,lj);
      }
      meio.replaceChildren(cx);
      if(foco){alvo.tabIndex=-1;alvo.focus({preventScroll:true})}
    }
    function vira(){fase='r';pinta(true)}
    function passa(){
      if(i+1<N){i++;fase='p'}else fase='f';
      pinta(true);
    }
    /* Tela cheia: o resto da página fica inerte, então o foco não escapa */
    function cheia(v){
      deck.classList.toggle('estudo',v);
      d.documentElement.classList.toggle('trava',v);
      if(v){
        volta=d.activeElement;
        deck.setAttribute('role','dialog');
        deck.setAttribute('aria-modal','true');
        deck.setAttribute('aria-label','Modo de estudo');
        for(var n=deck;n!==d.body;n=n.parentElement){
          Array.prototype.forEach.call(n.parentElement.children,function(s){if(s!==n&&!s.inert){s.inert=true;fora.push(s)}});
        }
        ($('.bt',deck)||$('.deck-meio button',deck)||$('.sair',deck)).focus();
      }else{
        ['role','aria-modal','aria-label'].forEach(function(a){deck.removeAttribute(a)});
        fora.forEach(function(s){s.inert=false});
        fora=[];
        if(volta)volta.focus();
      }
    }
    $('.tela',deck).addEventListener('click',function(){cheia(true)});
    $('.sair',deck).addEventListener('click',function(){cheia(false)});
    d.addEventListener('keydown',function(e){
      if(!deck.classList.contains('estudo'))return;
      if(e.key==='Escape')cheia(false);
      else if(fase==='r'&&/^[123]$/.test(e.key))passa();
      else if(fase==='p'&&(e.key===' '||e.key==='Enter')&&!e.target.closest('button')){e.preventDefault();vira()}
    });
    /* Trocar de matéria (página inicial): lê os 10 cards da página da matéria */
    var sel=$('.escolha select',deck);
    if(sel){
      var pedido=0;
      var troca=function(){
        var op=sel.options[sel.selectedIndex],url='/materias/'+sel.value+'/',meu=++pedido;
        fetch(url).then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(t){
          if(meu!==pedido)return;
          var o=$('.deck',new DOMParser().parseFromString(t,'text/html')),c=o?le(o):[];
          if(!c.length)throw 0;
          cards=c;N=c.length;total=o.dataset.total;i=0;fase='p';
          $('.escolha .nm',deck).textContent=$('.estudo-nome',deck).textContent=op.textContent;
          $('.escolha .mi use',deck).setAttribute('href','/assets/icones.svg#'+op.dataset.ic);
          pinta(false);
        }).catch(function(){if(meu===pedido)location.href=url});
      };
      sel.addEventListener('change',troca);
      if(!sel.options[sel.selectedIndex].defaultSelected)troca();
    }
    pinta(false);
  });

  /* Índice do artigo acompanha a leitura */
  var links=$$('.indice a');
  if(links.length&&'IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(!e.isIntersecting)return;
      links.forEach(function(a){
        if(a.hash==='#'+e.target.id)a.setAttribute('aria-current','true');
        else a.removeAttribute('aria-current');
      });
    })},{rootMargin:'-100px 0px -65% 0px'});
    $$('.prosa h2[id]').forEach(function(h){io.observe(h)});
  }
})();
