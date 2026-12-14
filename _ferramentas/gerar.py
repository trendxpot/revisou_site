"""Gera a página inicial, as de matérias e artigos, o sitemap, o robots.txt e o llms.txt.

    python _ferramentas/gerar.py

Entrada: materias.py (nomes e textos), artigos.py e amostra.json (total de cards e os 10
cards fixos de cada matéria). Regra do projeto: só esses 10 cards por matéria vão a público,
e nenhuma página mostra nomes ou quantidade de tópicos e subtópicos.
O gerador só regrava arquivos: página que sair de materias.py ou artigos.py deve ser apagada à mão.
"""
import json, re, sys, unicodedata
from html import escape
from pathlib import Path
from materias import MATERIAS, GRUPOS
from artigos import ARTIGOS, DATA, DATA_ISO
import inicio as pag_inicio

RAIZ = Path(__file__).resolve().parent.parent
SITE = "https://revisou.com"
PLAY = "https://play.google.com/store/apps/details?id=com.wz.revisou"
IOS = "https://apps.apple.com/br/app/revisou/id6826603370"
MES = "dezembro de 2026"
CORES = ["", "az", "vd", "lj", "rs", "vm"]

ic = lambda n, c="": f'<svg{f" class={chr(34)}{c}{chr(34)}" if c else ""} aria-hidden="true"><use href="/assets/icones.svg#{n}"/></svg>'
num = lambda n: f"{n:,}".replace(",", ".")
ordem = lambda t: unicodedata.normalize("NFD", t).encode("ascii", "ignore").lower()
limpa = lambda h: re.sub(r"<[^>]+>", "", h)
ld = lambda *o: "".join('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **x}, ensure_ascii=False).replace("</", "<\\/") + "</script>\n" for x in o)

dados = {d["nome"]: d for d in json.loads((RAIZ / "_ferramentas/amostra.json").read_text(encoding="utf-8"))}
assert set(dados) == set(MATERIAS) and all(len(d["cards"]) == 10 for d in dados.values())
mats = sorted(({"nome": v[0], "slug": v[1], "g": v[2], "ic": v[3], "cor": v[4], "dica": v[5], "busca": k + " " + v[0], **{x: dados[k][x] for x in ("total", "cards")}} for k, v in MATERIAS.items()), key=lambda m: -m["total"])
TOTAL, N = sum(m["total"] for m in mats), len(mats)
MAIS_DE = f"mais de {num(TOTAL // 10000 * 10000).replace('.000', ' mil')}"

MENU = [("materias", "Matérias", "/materias/"), ("jogos", "Jogos", "/#jogos"), ("inteligente", "Revisão Inteligente", "/#inteligente"), ("artigos", "Artigos", "/artigos/"), ("suporte", "Suporte", "/suporte.html")]


def topo(ativo):
    cur = lambda k: ' aria-current="page"' if k == ativo else ""
    return f'''<header class="t-topo"><div class="t-in">
<a class="t-logo" href="/" aria-label="Revisou, início"><picture><source media="(max-width:900px)" srcset="/uploads/logo.svg"><img src="/uploads/logo-3d.svg" alt="Revisou" width="151" height="42"></picture></a>
<nav aria-label="Principal"><ul class="t-links">{"".join(f'<li><a href="{h}"{cur(k)}>{t}</a></li>' for k, t, h in MENU)}</ul></nav>
<div class="t-fim"><a class="t-cta" href="/baixar.html">Baixar app{ic("arrow-right")}</a><button class="t-menu" type="button" aria-expanded="false" aria-controls="t-painel" aria-label="Abrir menu">{ic("menu")}</button></div>
</div><nav class="t-painel" id="t-painel" aria-label="Menu do celular" hidden>{"".join(f'<a href="{h}"{cur(k)}>{t}{ic("chevron-right")}</a>' for k, t, h in MENU)}<a class="t-cta" href="/baixar.html">Baixar app{ic("arrow-right")}</a></nav></header>'''


RODAPE = f'''<footer class="t-rodape"><div><span>© 2026 Revisou</span><nav aria-label="Rodapé"><a href="/termos-de-uso.html">Termos de uso</a><a href="/politica-de-privacidade.html">Privacidade</a><a href="/suporte.html">Suporte</a><a href="https://www.instagram.com/revisou.concursos/" target="_blank" rel="noopener" aria-label="Instagram do Revisou">{ic("instagram")}@revisou.concursos</a></nav></div></footer>'''


def lojas(origem):
    ref = f"&amp;referrer=utm_source%3Dsite%26utm_medium%3Dorganico%26utm_campaign%3D{origem}"
    return f'''<div class="lojas"><a class="loja" href="{PLAY}{ref}" target="_blank" rel="noopener">{ic("play")}<span><small>Baixar no</small><b>Google Play</b></span></a><a class="loja ios" href="{IOS}" target="_blank" rel="noopener">{ic("smartphone")}<span><small>Baixar na</small><b>App Store</b></span></a></div>'''


def faixa(titulo, texto, origem):
    return f'''<section class="noite"><div class="wrap"><div><h2>{titulo}</h2><p>{texto}</p>{lojas(origem)}</div><img class="arte" src="/assets/arte.svg" alt="" width="290" height="224" loading="lazy"></div></section>'''


def trilha(*itens):
    li = [f'<li><a href="{h}">{escape(t)}</a>{ic("chevron-right")}</li>' for t, h in itens[:-1]]
    return '<nav class="trilha" aria-label="Você está em"><ol>' + "".join(li) + f'<li aria-current="page">{escape(itens[-1][0])}</li></ol></nav>'


def ld_trilha(*itens):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t, "item": SITE + h} for i, (t, h) in enumerate(itens)]}


def deck(nome, cards, total=""):
    n = len(cards)
    return f'''<div class="deck" data-total="{total}"><div class="estudo-topo"><img src="/uploads/logo-3d.svg" alt="Revisou" width="151" height="42"><button class="sair" type="button">{ic("minimize")}Sair da tela cheia</button></div><p class="estudo-nome">{escape(nome)}</p>
<div class="deck-in"><div class="deck-topo">{ic("layers")}<span class="conta">1 de {n}</span><span class="barra" aria-hidden="true"><i style="transform:scaleX({1 / n})"></i></span><button class="tela" type="button" aria-label="Estudar em tela cheia">{ic("maximize")}</button></div><div class="deck-meio"></div>
<dl class="qa">{"".join(f"<div><dt>{escape(f)}</dt><dd>{escape(b)}</dd></div>" for f, b in cards)}</dl></div>
<p class="teclas" aria-hidden="true"><span><kbd>1</kbd>Errei</span><span><kbd>2</kbd>Difícil</span><span><kbd>3</kbd>Acertei</span><span><kbd>Esc</kbd>Sair</span></p></div>'''


def cartao(m, h, cor=None):
    return f'<a class="mat" href="/materias/{m["slug"]}/"><span class="ico {m["cor"] if cor is None else cor}">{ic(m["ic"])}</span>{ic("arrow-right", "seta")}<{h}>{escape(m["nome"])}</{h}><p>{num(m["total"])} cards</p></a>'


def pagina(caminho, titulo, desc, ativo, corpo, dados_ld=(), extra="", indexar=True, tipo="website", estilo=""):
    url = SITE + caminho
    html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{escape(titulo)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#6E5CEC">
{f'<link rel="canonical" href="{url}">' if indexar else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Revisou">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(titulo)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE}/assets/compartilhar.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/uploads/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/topo.css">
<link rel="stylesheet" href="/assets/site.css">{estilo}
<script>document.documentElement.className='js'</script>
{ld(*dados_ld)}</head>
<body>
<a class="pular" href="#conteudo">Ir para o conteúdo</a>
{topo(ativo)}
<main id="conteudo">
{corpo}
</main>
{RODAPE}
{extra}<script src="/assets/site.js" defer></script>
</body>
</html>
'''
    html = re.sub(r"[ \t]+\n", "\n", html)
    arq = RAIZ / caminho.lstrip("/") / "index.html" if caminho.endswith("/") else RAIZ / caminho.lstrip("/")
    arq.parent.mkdir(parents=True, exist_ok=True)
    arq.write_text(html, encoding="utf-8", newline="\n")


def inicio():
    org = {"@type": "Organization", "@id": SITE + "/#revisou", "name": "Revisou", "url": SITE + "/", "logo": SITE + "/uploads/Rev_S.png", "sameAs": ["https://www.instagram.com/revisou.concursos/", PLAY, IOS]}
    site = {"@type": "WebSite", "name": "Revisou", "url": SITE + "/", "inLanguage": "pt-BR", "publisher": {"@id": SITE + "/#revisou"}}
    app = {"@type": "MobileApplication", "name": "Revisou", "operatingSystem": "Android, iOS", "applicationCategory": "EducationalApplication", "inLanguage": "pt-BR", "url": SITE + "/", "installUrl": [PLAY, IOS], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"}, "description": f"Aplicativo gratuito de flashcards para concursos públicos: {MAIS_DE} cards prontos em {N} matérias, Revisão Inteligente e 5 jogos.", "publisher": {"@id": SITE + "/#revisou"}}
    pagina("/", "Revisou: flashcards grátis para concursos públicos", f"App gratuito com {MAIS_DE} flashcards em {N} matérias de concursos. Experimente 10 agora, sem cadastro, e revise no momento certo.", "", pag_inicio.corpo(sys.modules[__name__]), [org, site, app],
           estilo='\n<link rel="stylesheet" href="/assets/inicio.css">', extra='<script src="/assets/inicio.js" defer></script>\n')


def materias():
    itens = "".join(f'<li data-g="{m["g"]}" data-n="{escape(m["busca"])}">{cartao(m, "h2")}</li>' for m in mats)
    bts = "".join(f'<button type="button" data-g="{k}" aria-pressed="{"true" if k == "todas" else "false"}">{t}</button>' for k, t in GRUPOS)
    cam = [("Início", "/"), ("Matérias", "/materias/")]
    corpo = f'''<section class="abre"><div class="wrap">{trilha(*cam)}<h1>Flashcards para concursos em <b>{N} matérias</b></h1><p class="sub">Escolha uma matéria e experimente 10 cards sem cadastro.</p>
<label class="busca">{ic("search")}<span class="sr">Busque uma matéria</span><input id="busca" type="search" placeholder="Busque uma matéria" autocomplete="off"><kbd aria-hidden="true">/</kbd></label></div></section>
<section class="lista"><div class="wrap"><div class="filtros" role="group" aria-label="Filtrar por área">{bts}</div><p class="sr" id="resultado" aria-live="polite"></p><ul class="grade">{itens}</ul><p class="vazio" hidden>Nenhuma matéria com esse nome. Tente outra palavra.</p></div></section>
{faixa("Todas as matérias estão no app", f"Baixe grátis o Revisou e estude com {MAIS_DE} flashcards prontos.", "materias")}'''
    pagina("/materias/", f"Flashcards para concursos em {N} matérias | Revisou", f"{MAIS_DE.capitalize()} flashcards prontos em {N} matérias de concursos públicos. Escolha uma matéria e experimente 10 cards sem cadastro.", "materias", corpo,
           [ld_trilha(*cam), {"@type": "CollectionPage", "name": f"Flashcards para concursos em {N} matérias", "url": SITE + "/materias/", "inLanguage": "pt-BR", "mainEntity": {"@type": "ItemList", "numberOfItems": N, "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": m["nome"], "url": f'{SITE}/materias/{m["slug"]}/'} for i, m in enumerate(mats)]}}])


def materia(m):
    nome, tot = m["nome"], num(m["total"])
    e = escape(nome)
    cam = [("Início", "/"), ("Matérias", "/materias/"), (nome, f'/materias/{m["slug"]}/')]
    # Quatro vizinhas do mesmo grupo, em roda: assim toda matéria recebe links de outras
    grupo = [x for x in mats if x["g"] == m["g"]]
    i = grupo.index(m)
    outras = [grupo[(i + k) % len(grupo)] for k in range(1, 5)]
    faq = [("Preciso me cadastrar para experimentar os cards?", f"Não. Você pode responder a 10 cards de {nome} aqui mesmo, sem criar uma conta. Para continuar a revisão, baixe o app Revisou."),
           ("O Revisou é gratuito?", f"Sim. No app, você pode revisar todas as {N} matérias e jogar sem pagar."),
           ("Como funciona a Revisão Inteligente?", "Depois de cada card, você marca “Errei”, “Difícil” ou “Acertei”. O app usa essa resposta para decidir quando o card volta: o que você erra aparece mais cedo, e o que acerta, mais tarde."),
           (f"Quantos cards de {nome} há no app?", f"São {tot} cards, pela contagem de {MES}. No total, o Revisou tem {MAIS_DE} cards em {N} matérias."),
           ("O Revisou está disponível para Android e iPhone?", "Sim. O app está no Google Play, para Android, e na App Store, para iPhone.")]
    san = "".join(f'<details name="faq"{" open" if k == 0 else ""}><summary>{escape(p)}{ic("plus", "mais")}{ic("minus", "menos")}</summary><p>{escape(r)}</p></details>' for k, (p, r) in enumerate(faq))
    corpo = f'''<section class="abre"><div class="wrap">{trilha(*cam)}<h1>Flashcards de <b>{e}</b> para concursos</h1><p class="sub"><b>{tot} cards prontos no app.</b> Experimente 10 agora, sem cadastro.</p>
{deck(nome, m["cards"], tot)}</div></section>
<section class="sec"><div class="wrap"><div class="centro"><h2>Como estudar {e}</h2><p>{escape(m["dica"])}</p></div><div class="tres">
<div class="bloco"><span class="ico">{ic("copy")}</span><h3>Cards prontos</h3><p>Escolha {e} no app e comece a revisar sem precisar criar seus próprios cards.</p></div>
<div class="bloco"><span class="ico">{ic("calendar-clock")}</span><h3>Revisão no momento certo</h3><p>Com a Revisão Inteligente, os cards que você erra voltam mais cedo. Os que você acerta voltam mais tarde.</p></div>
<div class="bloco"><span class="ico">{ic("gamepad-2")}</span><h3>Jogos com os seus cards</h3><p>Use os mesmos cards nos 5 jogos do Revisou. Você pode jogar contra o relógio ou desafiar um amigo.</p></div></div></div></section>
<section class="sec cinza"><div class="wrap faq"><div><h2>Perguntas frequentes</h2><a class="vai" href="/suporte.html">Falar com o suporte{ic("arrow-right")}</a></div><div class="sanfona">{san}</div></div></section>
<section class="sec"><div class="wrap"><div class="cab"><h2>Outras matérias</h2><a class="vai" href="/materias/">Explorar matérias{ic("arrow-right")}</a></div><ul class="quatro">{"".join(f"<li>{cartao(o, 'h3')}</li>" for o in outras)}</ul></div></section>
{faixa("Revise melhor. Lembre por mais tempo.", f"{MAIS_DE.capitalize()} flashcards em {N} matérias para concursos, em um app 100% gratuito.", m["slug"])}'''
    quiz = {"@type": "Quiz", "name": f"10 flashcards de {nome}", "about": {"@type": "Thing", "name": nome}, "educationalLevel": "Concurso público", "inLanguage": "pt-BR", "url": SITE + cam[-1][1], "publisher": {"@id": SITE + "/#revisou"},
            "hasPart": [{"@type": "Question", "eduQuestionType": "Flashcard", "text": f, "acceptedAnswer": {"@type": "Answer", "text": b}} for f, b in m["cards"]]}
    pagina(cam[-1][1], f"Flashcards de {nome} para concursos | Revisou", f"{tot} flashcards de {nome} prontos no app gratuito Revisou. Experimente 10 cards agora, sem cadastro, e veja como estudar a matéria para concursos.", "materias", corpo,
           [ld_trilha(*cam), quiz, {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in faq]}],
           extra=f'<div class="fixo"><a href="/baixar.html">Baixar app grátis{ic("arrow-right")}</a></div>\n')


def ld_artigo(titulo, desc, cam):
    return {"@type": "Article", "headline": titulo, "description": desc, "datePublished": DATA_ISO, "dateModified": DATA_ISO, "inLanguage": "pt-BR", "mainEntityOfPage": SITE + cam, "image": SITE + "/assets/compartilhar.png", "author": {"@id": SITE + "/#revisou", "@type": "Organization", "name": "Revisou", "url": SITE}, "publisher": {"@id": SITE + "/#revisou", "@type": "Organization", "name": "Revisou", "url": SITE}}


def artigo(a):
    cam = [("Início", "/"), ("Artigos", "/artigos/"), (a["curto"], f'/artigos/{a["slug"]}/')]
    d = deck(*a["deck"]) if a.get("deck") else ""
    nt, np = a["nota"]
    nota = f'<div class="nota-rev">{ic("calendar-clock")}<div><b>{nt}</b><p>{np}</p></div></div>'
    prosa = "".join(f'<h2 id="{i}">{t}</h2>{h}' for i, t, h in a["secoes"]).replace("%DECK%", d).replace("%NOTA%", nota)
    ind = "".join(f'<a href="#{i}"{" aria-current=true" if k == 0 else ""}>{t}</a>' for k, (i, t, _) in enumerate(a["secoes"]))
    corpo = f'''<section class="abre"><div class="wrap">{trilha(*cam)}<h1>{a["titulo"]}</h1><p class="data">{ic("calendar-days")}Atualizado em {DATA}</p><div class="resumo"><span class="ico">{ic("lightbulb")}</span><p><b>Em resumo</b> · {a["resumo"]}</p></div></div></section>
<div class="wrap artigo"><nav class="indice" aria-label="Neste artigo"><p>{ic("list")}Neste artigo</p>{ind}</nav><article class="prosa">{prosa}</article></div>
{faixa("Revise melhor. Lembre por mais tempo.", "Baixe grátis o Revisou e pratique com flashcards prontos para concursos.", a["slug"])}'''
    pagina(cam[-1][1], f'{limpa(a["titulo"])} | Revisou', a["desc"], "artigos", corpo, [ld_trilha(*cam), ld_artigo(limpa(a["titulo"]), a["desc"], cam[-1][1])], tipo="article")


def comparativo():
    cam = [("Início", "/"), ("Artigos", "/artigos/"), ("Revisou ou Anki", "/artigos/revisou-ou-anki/")]
    linhas = [("layers", "Cards prontos para concursos", f"{MAIS_DE.capitalize()} cards em {N} matérias.", "Você pode buscar baralhos compartilhados pela comunidade."),
              ("square-pen", "Criação dos próprios cards", "O foco está nos cards prontos, mas você pode criar os seus ou importar de um arquivo.", "Você cria e edita seus cards e escolhe como eles aparecem."),
              ("calendar-clock", "Revisão espaçada", "A Revisão Inteligente ajusta os intervalos conforme suas respostas.", "O Anki agenda as revisões e permite ajustar os intervalos."),
              ("gamepad-2", "Jogos", "5 jogos integrados ao app, com os cards que você estuda.", "No computador, há jogos disponíveis por meio de complementos.")]
    tab = "".join(f'<tr><th scope="row"><span>{ic(i)}{t}</span></th><td>{a}</td><td>{b}</td></tr>' for i, t, a, b in linhas)
    lis = lambda *x: '<ul class="checks">' + "".join(f"<li>{ic('check')}<span>{t}</span></li>" for t in x) + "</ul>"
    fora = lambda t, h: f'<a href="{h}" target="_blank" rel="noopener">{t}{ic("arrow-up-right")}</a>'
    tit = "Revisou ou Anki: qual usar para concursos?"
    desc = "Compare Revisou e Anki para concursos: cards prontos, criação dos próprios cards, revisão espaçada e jogos. Veja quando escolher cada um."
    corpo = f'''<section class="abre"><div class="wrap">{trilha(*cam)}<h1><b>Revisou ou Anki:</b> qual usar para concursos?</h1><p class="data">{ic("calendar-days")}Atualizado em {DATA}</p><div class="resumo"><span class="ico">{ic("scale")}</span><p>Escolha o <b>Revisou</b> se quiser começar com cards prontos para concursos. Prefira o <b>Anki</b> se quiser criar e personalizar seus próprios cards. Os dois usam revisão espaçada.</p></div></div></section>
<section class="sec"><div class="wrap"><h2>O que muda na prática?</h2><div class="tab"><table><colgroup><col><col><col></colgroup><thead><tr><th scope="col">Recurso</th><th scope="col">Revisou</th><th scope="col">Anki</th></tr></thead><tbody>{tab}</tbody></table></div>
<p class="fontes"><span>Para consultar</span><a href="/">Site do Revisou{ic("arrow-right")}</a>{fora("Manual do Anki", "https://docs.ankiweb.net/")}{fora("AnkiWeb", "https://ankiweb.net/")}</p></div></section>
<section class="sec cinza"><div class="wrap dois"><div class="bloco"><span class="ico">{ic("book-open-check")}</span><h2>Escolha o <span class="deg">Revisou</span> se...</h2>{lis("Você prefere abrir o app e começar a revisar.", "Você procura material voltado para concursos.", "Você gosta de alternar revisão e jogos.")}</div>
<div class="bloco"><span class="ico">{ic("square-pen")}</span><h2>Escolha o <span class="deg">Anki</span> se...</h2>{lis("Você quer transformar suas anotações em cards.", "Você quer personalizar o formato das perguntas.", "Você gosta de ajustar os intervalos de revisão.")}</div></div></section>
{faixa("Experimente o Revisou", "Baixe o app gratuito, escolha uma matéria e comece a revisar.", "revisou-ou-anki")}'''
    pagina(cam[-1][1], f"{tit} | Revisou", desc, "artigos", corpo, [ld_trilha(*cam), ld_artigo(tit, desc, cam[-1][1])], tipo="article")
    return {"slug": "revisou-ou-anki", "titulo": tit, "desc": desc, "icone": "scale", "cor": "rs"}


def artigos(lista):
    cam = [("Início", "/"), ("Artigos", "/artigos/")]
    it = "".join(f'<li><a class="mat" href="/artigos/{a["slug"]}/"><span class="ico {a["cor"]}">{ic(a["icone"])}</span>{ic("arrow-right", "seta")}<h2>{limpa(a["titulo"])}</h2><p>{a["desc"]}</p></a></li>' for a in lista)
    corpo = f'''<section class="abre"><div class="wrap">{trilha(*cam)}<h1>Artigos para <b>estudar melhor</b></h1><p class="sub">Guias curtos sobre revisão, memória e flashcards para concursos.</p></div></section>
<div class="wrap"><ul class="arts">{it}</ul></div>
{faixa("Revise melhor. Lembre por mais tempo.", "Baixe grátis o Revisou e pratique com flashcards prontos para concursos.", "artigos")}'''
    pagina("/artigos/", "Artigos sobre revisão e flashcards para concursos | Revisou", "Guias curtos sobre como revisar para concurso, usar flashcards e lembrar o que você estudou.", "artigos", corpo, [ld_trilha(*cam)])


def nao_achou():
    pagina("/404.html", "Página não encontrada | Revisou", "Esta página não existe ou mudou de endereço.", "", f'''<section class="abre"><div class="wrap"><h1>Não encontramos <b>esta página</b></h1><p class="sub">O endereço pode ter mudado. Escolha uma matéria ou volte ao início.</p><p class="sub"><a class="vai" href="/materias/">Ver as matérias{ic("arrow-right")}</a></p></div></section>
{faixa("Revise melhor. Lembre por mais tempo.", "Baixe grátis o Revisou e pratique com flashcards prontos para concursos.", "404")}''', indexar=False)


def apoio(lista):
    urls = ["/", "/materias/"] + [f'/materias/{m["slug"]}/' for m in mats] + ["/artigos/"] + [f'/artigos/{a["slug"]}/' for a in lista] + ["/suporte.html", "/termos-de-uso.html", "/politica-de-privacidade.html"]
    grava = lambda n, t: (RAIZ / n).write_text(t, encoding="utf-8", newline="\n")
    datado = lambda u: "" if u.endswith(".html") else f"<lastmod>{DATA_ISO}</lastmod>"
    grava("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc>{datado(u)}</url>\n" for u in urls) + "</urlset>\n")
    grava("robots.txt", f"# Buscadores e assistentes de IA são bem-vindos.\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    grava("llms.txt", f"""# Revisou

> Aplicativo brasileiro e gratuito de flashcards para concursos públicos, para Android e iPhone. Tem {MAIS_DE} cards prontos em {N} matérias, revisão espaçada (Revisão Inteligente) e 5 jogos com os mesmos cards.

- Para quem: pessoas que estudam para concursos públicos no Brasil.
- Como funciona: a pessoa responde de memória, vira o card e marca "Errei", "Difícil" ou "Acertei". O app usa a resposta para decidir quando o card volta.
- Também permite criar os próprios cards e importar de um arquivo.
- Preço: gratuito, com todas as matérias e os jogos.
- Idioma: português do Brasil.
- Contagem de cards: {num(TOTAL)}, em {MES}.
- O site mostra uma amostra de 10 cards por matéria. O conteúdo completo está no app.

## Baixar

- [Google Play]({PLAY})
- [App Store]({IOS})

## Páginas principais

- [Todas as matérias]({SITE}/materias/)
""" + "".join(f'- [{limpa(a["titulo"])}]({SITE}/artigos/{a["slug"]}/): {a["desc"]}\n' for a in lista) + f"- [Suporte]({SITE}/suporte.html)\n\n## Matérias\n\n" + "".join(f'- [{m["nome"]}]({SITE}/materias/{m["slug"]}/): {num(m["total"])} cards\n' for m in mats))
    return len(urls)


if __name__ == "__main__":
    inicio()
    materias()
    for m in mats:
        materia(m)
    lista = [ARTIGOS[0], comparativo()] + ARTIGOS[1:]
    for a in ARTIGOS:
        artigo(a)
    artigos(lista)
    nao_achou()
    print(apoio(lista), "endereços no sitemap;", N, "matérias;", num(TOTAL), "cards no app")
