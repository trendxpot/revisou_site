/* Jogos da página inicial: abas e "Ligue os pares" jogável */
(function(){
  'use strict';
  var d=document;
  function $$(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))}

  var abas=$$('.pilulas [role=tab]');
  function escolhe(k,foco){
    abas.forEach(function(a,i){
      var on=i===k;
      a.setAttribute('aria-selected',on);
      a.tabIndex=on?0:-1;
      d.getElementById(a.getAttribute('aria-controls')).hidden=!on;
    });
    if(foco)abas[k].focus();
  }
  abas.forEach(function(a,k){
    a.addEventListener('click',function(){escolhe(k)});
    a.addEventListener('keydown',function(e){
      var n={ArrowRight:(k+1)%abas.length,ArrowLeft:(k+abas.length-1)%abas.length,Home:0,End:abas.length-1}[e.key];
      if(n!=null){e.preventDefault();escolhe(n,true)}
    });
  });

  var fios=d.querySelector('.fios'),diz=d.getElementById('pares-diz'),A=$$('[data-a]'),B=$$('[data-b]'),sel=null,feitos=0;
  function marca(b){
    A.concat(B).forEach(function(x){if(!x.classList.contains('feito'))x.setAttribute('aria-pressed',x===b)});
    sel=b;
  }
  function liga(a,b){
    var y=function(x,l){return 24+60*l.indexOf(x)},p=d.createElementNS('http://www.w3.org/2000/svg','path');
    p.setAttribute('d','M0 '+y(a,A)+'C50 '+y(a,A)+' 50 '+y(b,B)+' 100 '+y(b,B));
    fios.appendChild(p);
    [a,b].forEach(function(x){x.classList.add('feito');x.removeAttribute('aria-pressed');x.setAttribute('aria-disabled','true')});
    feitos++;
  }
  function toca(b){
    if(b.classList.contains('feito'))return;
    var lado=b.hasAttribute('data-a');
    if(!sel||sel.hasAttribute('data-a')===lado){marca(b);return}
    var a=lado?b:sel,c=lado?sel:b;
    if(a.dataset.a===c.dataset.b){
      liga(a,c);
      marca(null);
      diz.textContent=feitos===A.length?'Tudo certo! Você ligou os três pares.':'Certo: '+a.textContent+' com '+c.textContent+'.';
      if(feitos===A.length){
        d.querySelector('#jogo-pares>p').textContent='Tudo certo! No app tem muito mais.';
      }
    }else{
      marca(null);
      diz.textContent='Não é esse par. Tente de novo.';
      [a,c].forEach(function(x){x.classList.add('erro');setTimeout(function(){x.classList.remove('erro')},450)});
    }
  }
  A.concat(B).forEach(function(b){b.addEventListener('click',function(){toca(b)})});
  fios.setAttribute('viewBox','0 0 100 168');
  liga(A[0],B[1]);
  marca(A[1]);
})();
