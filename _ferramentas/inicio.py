# Página inicial. Recebe o módulo do gerador (g) para usar os mesmos ícones, cards e botões.
from html import escape


def celular(aba, corpo):
    abas = [("home", "Hoje"), ("book", "Biblioteca"), ("game", "Jogos"), ("bars", "Progresso"), ("user", "Conta")]
    barra = "".join(f'<span{" class=on" if n == aba else ""}><i>{AP(i)}</i>{n}</span>' for i, n in abas)
    return f'<div class="cel"><div class="visor"><div class="app">{corpo}</div><div class="abas">{barra}</div></div></div>'


AP = lambda n: f'<svg><use href="/assets/icones.svg#app-{n}"/></svg>'
linha = lambda i, cor, t, s: f'<div class="item"><i class="{cor}">{AP(i)}</i><div><b>{t}</b><small>{s}</small></div></div>'
destaque = lambda a, b, c, d: f'<div class="dest"><small>{a}</small><b>{b}</b><span>{c}</span><em>{d}</em></div>'

HOJE = "<h4>Hoje</h4><p>Sua revisão do dia está pronta.</p>" + destaque("Para hoje", "24 cards para revisar", "3 matérias da sua área", "Revisar agora") + linha("book", "", "Direito Constitucional", "10 cards") + linha("book", "v", "Português", "8 cards") + linha("book", "a", "Informática", "6 cards")
JOGOS = "<h4>Jogos</h4><p>Estude jogando, com os cards da sua área.</p>" + destaque("Desafio do dia", "Contra o relógio", "60 s · toda a sua área", "Jogar") + linha("search", "r", "Pegadinha da banca", "Ache a palavra trocada") + linha("link", "v", "Ligue os pares", "Termo com definição") + linha("abc", "a", "Forca", "Descubra o termo pela dica")


def corpo(g):
    ic, num, mats = g.ic, g.num, g.mats
    quatro = [next(m for m in mats if m["slug"] == s) for s in ("direito-administrativo", "portugues", "direito-constitucional", "administracao-publica")]
    prim = quatro[0]
    lista = "".join(f'<li><a href="/materias/{m["slug"]}/"><span class="ico {m["cor"]}">{ic(m["ic"])}</span><span><b>{escape(m["nome"])}</b><small>{num(m["total"])} cards</small></span>{ic("arrow-right", "seta")}</a></li>' for m in quatro)
    opcoes = "".join(f'<option value="{m["slug"]}" data-ic="{m["ic"]}">{escape(m["nome"])}</option>' for m in sorted(mats, key=lambda m: g.ordem(m["nome"])))
    opcoes = opcoes.replace(f'value="{prim["slug"]}"', f'value="{prim["slug"]}" selected')
    escolha = f'<div class="deck-mat"><label class="escolha">{ic(prim["ic"], "mi")}<span class="nm">{escape(prim["nome"])}</span>{ic("chevron-down", "ch")}<span class="sr">Trocar a matéria</span><select>{opcoes}</select></label><button class="tela" type="button" aria-label="Estudar em tela cheia">{ic("maximize")}</button></div>'
    tela = f'<button class="tela" type="button" aria-label="Estudar em tela cheia">{ic("maximize")}</button>'
    deck = g.deck(prim["nome"], prim["cards"], num(prim["total"])).replace(tela, "").replace('<div class="deck-topo">', escolha + '<div class="deck-topo">').replace('<div class="deck" ', '<div class="deck" id="experimentar" data-dica="Pense na resposta antes de virar o card." ')
    loja = lambda cls: g.lojas("inicio").replace('class="lojas"', f'class="lojas {cls}"')

    nomes = [("pares", "Ligue os pares", "link"), ("relogio", "Contra o relógio", "timer"), ("duelo", "Duelo", "swords"), ("pegadinha", "Pegadinha da banca", "text-search"), ("forca", "Forca", "whole-word")]
    abas = "".join(f'<button type="button" role="tab" id="aba-{k}" aria-controls="jogo-{k}" aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else " tabindex=-1"}>{ic(c)}{n}</button>' for i, (k, n, c) in enumerate(nomes))
    tempo = lambda t: f'<span class="tempo">{ic("timer")}{t}</span>'
    par = lambda lado, itens: f'<div class="col">{"".join(f"<button type=button data-{lado}={k}>{t}</button>" for k, t in itens)}</div>'
    demos = {
        "pares": (tempo("00:42"), "Ligue cada palavra ao seu plural.", f'<div class="pares">{par("a", [(0, "Cidadão"), (1, "Pão"), (2, "Mão")])}<svg class="fios" viewBox="0 0 100 180" preserveAspectRatio="none" aria-hidden="true"></svg>{par("b", [(2, "Mãos"), (0, "Cidadãos"), (1, "Pães")])}</div><p class="sr" id="pares-diz" aria-live="polite"></p>'),
        "relogio": (tempo("60 s"), "A resposta está certa?", '<div class="cartao"><b>Quem pode propor ação popular?</b><span>Qualquer cidadão.</span></div><div class="sn"><span class="no">Errado</span><span class="si">Certo</span></div>'),
        "duelo": ("", "Desafie um amigo nas mesmas perguntas.", f'<div class="vs"><div><i>V</i><b>Você</b></div>{ic("swords")}<div><i class="o">A</i><b>Seu amigo</b></div></div><p class="obs">O duelo também fica aberto para quem quiser aceitar.</p>'),
        "pegadinha": ("", "Ache a palavra que a banca trocou.", '<div class="cartao frase">Compete <s>concorrentemente</s> à União legislar sobre direito civil, comercial e penal.</div><p class="obs"><b>O certo é “privativamente”.</b></p>'),
        "forca": ("", "Descubra o termo pela dica do card.", '<div class="cartao"><span>A administração só pode fazer o que a lei permite.</span></div><div class="letras" role="img" aria-label="Palavra de dez letras, parcialmente preenchida: L, E, em branco, A, L, em branco, D, A, D, E">' + "".join(f"<span>{c}</span>" for c in "LE AL DADE") + "</div>"),
    }
    paineis = "".join(f'<div class="jogo" role="tabpanel" id="jogo-{k}" aria-labelledby="aba-{k}"{"" if i == 0 else " hidden"}><div class="jt"><h3>{n}</h3>{demos[k][0]}</div><p>{demos[k][1]}</p>{demos[k][2]}</div>' for i, (k, n, _) in enumerate(nomes))
    volta = "".join(f'<li><span class="{c}">{ic(i)}</span><b>{t}</b><p>{d}</p></li>' for i, c, t, d in [("x", "r", "Errei", "Você revisa mais cedo."), ("minus", "a", "Difícil", "O card recebe mais atenção."), ("check", "v", "Acertei", "Você espera mais para revisar.")])
    art = lambda h, i, k, t: f'<li><a href="{h}"><span class="ico">{ic(i)}</span><span><small>{k}</small><b>{t}</b></span>{ic("arrow-right", "seta")}</a></li>'

    return f'''<section class="hero"><div class="wrap">
<div class="h-txt"><p class="gratis">{ic("circle-check")}App 100% gratuito</p><h1>Revise melhor. <b>Lembre por mais tempo.</b></h1>
<p class="lead">Flashcards prontos para concursos públicos. <span>O Revisou mostra o que revisar e quando.</span></p>
<div class="h-acao"><a class="cta" href="#experimentar">{ic("layers")}Experimentar 10 flashcards{ic("arrow-right")}</a><p>Grátis e sem cadastro, direto no navegador.</p>{loja("claras")}</div></div>
<div class="palco" role="img" aria-label="O app Revisou em três celulares: a aba Hoje, um flashcard de Direito Constitucional e a aba Jogos."><div class="p-in" aria-hidden="true">
<div class="lado e">{celular("Hoje", HOJE)}</div><div class="lado d">{celular("Jogos", JOGOS)}</div>
<div class="meio"><div class="cel"><div class="visor rev"><div class="rv-t"><span>✕</span><b>Direito Constitucional</b><em>1 de 10</em></div><div class="rv-b"><i></i></div>
<div class="vira"><div class="gira"><div class="face"><span class="selo">PERGUNTA</span><p>Quem pode propor ação popular?</p><small>{AP("bolt")}Responda de cabeça e confira</small></div><div class="face verso"><span class="selo">RESPOSTA</span><p>Qualquer cidadão.</p><small>{AP("book")}CF, art. 5º, LXXIII</small></div></div></div>
<div class="rv-a"><span class="mostra">Mostrar resposta</span><div><span class="r">Errei</span><span class="a">Difícil</span><span class="v">Acertei</span></div></div></div></div></div>
<div class="aviso um"><i class="v">{AP("check")}</i><span><b>Acertei</b>o card volta mais tarde</span></div><div class="aviso dois"><i>{AP("game")}</i><span><b>5 jogos</b>com os mesmos cards</span></div>
</div></div>
<ul class="numeros"><li><b>100 mil+</b>flashcards prontos</li><li><b>{len(mats)}</b>matérias</li><li><b>5</b>jogos</li></ul>
</div></section>

<section class="sec" id="materias"><div class="wrap provar">
<div class="pr-t"><p class="rot">{ic("book-open")}Matérias</p><h2>O que você quer revisar?</h2><p class="des">Experimente 10 cards aqui no site. No app gratuito, você tem acesso a {g.MAIS_DE}.</p></div>
<div class="pr-d">{deck}</div>
<div class="pr-l"><ul>{lista}</ul><a class="vai" href="/materias/">Ver as {len(mats)} matérias{ic("arrow-right")}</a></div>
</div></section>

<section class="sec lilas" id="inteligente"><div class="wrap par">
<div><p class="rot">{ic("calendar-clock")}Revisão Inteligente</p><h2 class="g">Cada card volta <span class="deg">no momento certo.</span></h2><p class="des">No app, você marca como foi sua resposta. O Revisou usa esse histórico para decidir quando mostrar o card de novo.</p></div>
<div class="volta"><h3>Quando este card volta?</h3><ul>{volta}</ul></div>
</div></section>

<section class="sec jogos" id="jogos"><div class="wrap par">
<div><p class="rot">{ic("gamepad-2")}Jogos</p><h2 class="g">Estude jogando.</h2><p class="des">Pratique com os mesmos cards em 5 jogos no app. Em cada jogo, você vê o que errou.</p><div class="pilulas" role="tablist" aria-label="Jogos do app">{abas}</div><p class="exemplo">Demonstrações com dados de exemplo.</p></div>
<div class="jgs">{paineis}</div>
</div></section>

<section class="sec"><div class="wrap"><div class="cab"><h2>Artigos para estudar melhor</h2><a class="vai" href="/artigos/">Ver artigos{ic("arrow-right")}</a></div>
<ul class="leia">{art("/artigos/como-revisar-para-concurso/", "book-open", "Guia de estudo", "Como revisar para concurso sem esquecer o que estudou")}{art("/artigos/revisou-ou-anki/", "scale", "Comparativo", "Revisou ou Anki: qual usar para concursos?")}</ul></div></section>
{g.faixa("O Revisou é gratuito?", f"Sim. No site, você testa 10 cards sem cadastro. No app, pode revisar todas as {len(mats)} matérias e jogar sem pagar.", "inicio")}'''
