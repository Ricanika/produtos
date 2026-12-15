#!/usr/bin/env python3
"""
O ARQUIVO QUE VAI PARA O PROJETISTA.

O visualizador e a ficha sao artifacts PRIVADOS: quem nao e o Ricardo nao
abre o link. E o visualizador busca o three.js num CDN, que trava atras do
firewall de muita empresa e nao abre offline. Entao o projetista precisa de
outra coisa: UM arquivo, que funciona com dois cliques, sem internet.

Este script monta esse arquivo a partir do visualizador - nao e uma segunda
copia mantida a mao. Ele faz tres coisas:

  1. troca o <script src> do CDN pelo three.js INLINE (vendor/three.min.js,
     r128, MIT). O arquivo passa de 160 kB para ~780 kB e deixa de depender
     de rede;
  2. acrescenta a FOLHA DE COTAS - tudo o que o projetista precisa para
     modelar, tirado dos modulos de calculo, nao digitado aqui;
  3. escreve, em primeira linha, o que NAO esta na malha de proposito, para
     ele nao perder tempo procurando: a fenda das travas, a dobradica viva
     do fecho, o ponto de injecao e a linha de fechamento.

O QUE AINDA VEM DA REDE: as FONTES, do Google. Sem internet o arquivo abre
igual e tudo funciona - a CSS tem fallback e o navegador usa a fonte do
sistema. So a tipografia muda. Nao vale embutir 400 kB de woff2 por isso: o
que o projetista precisa ler sao os numeros, e eles nao dependem da fonte.

A REGRA QUE MAIS PEGA QUEM MODELA ESTA PECA: o raio de canto NAO e constante.
Deslocar a secao para dentro em d tira d de cada lado E TIRA d DO RAIO. Quem
modela R10 em tudo erra o corpo, o fundo e a lamina do rotulo. Esta na folha,
em destaque.

Uso:  python3 gera-html-projetista.py
"""
import importlib.util, html, os, sys

_BASE = os.path.dirname(os.path.abspath(__file__))

def _mod(nome, arq):
    sp = importlib.util.spec_from_file_location(nome, os.path.join(_BASE, arq))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return m

cm = _mod('cm', 'calculo-modular.py')
cb = _mod('cb', 'calculo-bocal.py')
cr = _mod('cr', 'calculo-rotulo.py')

FONTE = os.path.join(_BASE, 'visualizador-3d.html')
LIB   = os.path.join(_BASE, 'vendor', 'three.min.js')
SAIDA = os.path.join(_BASE, 'projeto-potes-modulares.html')
CDN   = '<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>'


def n(v, c=2):
    return ('%.*f' % (c, v)).replace('.', ',')


def linhas_tabela(rows):
    out = []
    for r in rows:
        if r is None:
            out.append('<tr class="sep"><td colspan="3"></td></tr>')
        else:
            k, v, nota = r
            out.append('<tr><td class="k">%s</td><td class="v">%s</td>'
                       '<td class="n">%s</td></tr>'
                       % (html.escape(k), html.escape(v), html.escape(nota)))
    return '\n'.join(out)


def folha():
    P = cm.linha(cm.footprint())
    p0 = P[0]
    saia_o = p0['boca'] - 2 * cm.SAIA_FOLGA
    deck_u = saia_o - 2 * cm.SAIA_T
    nv = cm.nervuras(deck_u, deck_u - p0['dLW'])
    g = cb.geometria()
    L4 = cr.lamina(4)

    corpo = [
        ('Borda, face externa (medida máxima do corpo)', '%s × %s mm' % (n(p0['colar_l']), n(p0['colar_w'])), 'é a cota de cubagem do pote sozinho'),
        ('Corpo reto, no dente', '%s × %s mm' % (n(p0['corpo_l']), n(p0['corpo_w'])), 'seção constante daqui até o fundo'),
        ('Boca (furo no plano do topo)', '%s mm' % n(p0['boca']), 'recebe a saia da tampa'),
        ('Saída de extração', '%s°/lado' % n(cm.SAIDA, 2), 'na parede do pote; 3°/face nas feições'),
        ('Raio de canto externo, na borda', 'R%s' % n(cm.R_EXT, 1), 'ATENÇÃO: não é constante — ver regra abaixo'),
        None,
        ('Altura da borda, topo até o dente', '%s mm' % n(cm.BORDA_H), ''),
        ('Parede da borda', '%s mm' % n(cm.BORDA_PAR), 'topo em meia-cana R%s' % n(cm.ARRED)),
        ('Web horizontal', '%s mm' % n(cm.WEB_T), 'face de baixo = DENTE; face de cima = DEGRAU'),
        ('Dente (avanço do web para fora)', '%s mm/lado' % n(cm.DENTE), 'é onde a trava engata'),
        ('Degrau interno', '%s mm/lado' % n(cm.DENTE + cm.WALL[1] - cm.BORDA_PAR), 'é onde a placa de teca pousa'),
        ('Fundo', '%s mm' % n(cm.BASE_T), 'IGUAL nos quatro — é ele que trava o passo'),
        None,
        ('Módulo (passo)', '%s mm' % n(cm.M), 'altura = passo × módulos + %s' % n(cm.BASE_T)),
        ('Plano modular', '%s mm' % n(cm.Z_MOD), 'abaixo do topo da borda'),
    ]
    for p in P:
        corpo.append(('Pote de %d ml' % p['cap'],
                      'H %s · parede %s · piso elevado %s' % (n(p['H'], 1), n(p['w']), n(p['elev'])),
                      'cavidade %s ml, medida na malha' % n(p['vol'], 1)))

    tampa = [
        ('Deck', '%s mm' % n(cm.PP_DECK), 'é o plano modular, em %s' % n(cm.Z_MOD)),
        ('Aba sobre a borda', '%s mm' % n(cm.PP_FLANGE), ''),
        ('Saia', '%s mm de parede, folga %s/lado' % (n(cm.SAIA_T), n(cm.SAIA_FOLGA)), 'desce na boca'),
        ('Lingueta', '%s × %s mm, recuada %s/face' % (n(cm.LING_T), n(cm.LING_H), n(cm.RECUO)), 'é nela que o aro em U calça'),
        ('Farpa na ponta da lingueta', '%s mm/face' % n(cm.DENTE_ARO), 'rampa de entrada, degrau de 90° na saída'),
        None,
        ('Travas', '%d, uma por lado comprido' % cm.TRAVA_N, '%s%% do comprimento cada' % n(cm.TRAVA_FRAC * 100, 0)),
        ('Espessura / folga da trava', '%s / %s mm' % (n(cm.TRAVA_T), n(cm.TRAVA_FOLGA)), ''),
        ('Gancho avança sob o dente', '%s mm' % n(cm.TRAVA_FARPA), '%s%% do dente útil' % n(100 * cm.TRAVA_FARPA / (cm.DENTE - cm.DENTE_CHF), 0)),
        ('Rabo de abrir', '%s mm, abrindo %s para fora' % (n(cm.TRAVA_RABO), n(cm.TRAVA_BULGE)), 'é o que engrossa a LARGURA da tampa'),
        None,
        ('Lombadas sob o deck', '%d transversais, passo %s mm' % (len(nv['xs']), n(nv['px'], 1)), 'nenhuma célula fechada'),
        ('Seção da lombada', '%s na raiz, %s na ponta, h %s' % (n(cm.NERV_T), n(nv['t_pta']), n(cm.NERV_H)), 'saída %s°/face, crista em meia-cana R%s' % (n(cm.SAIDA_NERV, 0), n(nv['raio'], 2))),
        None,
        ('Medida máxima da tampa', '%s × %s mm' % (n(p0['colar_l'] + 2 * cm.TRAVA_FOLGA), n(p0['colar_w'] + 2 * (cm.TRAVA_FOLGA + cm.TRAVA_T + cm.TRAVA_BULGE))), 'é a cota de cubagem do conjunto'),
        ('Placa de teca', '%s × %s × %s mm' % (n(p0['colar_l'] - 2 * (cm.SAIA_FOLGA + cm.BORDA_PAR)), n(p0['colar_w'] - 2 * (cm.SAIA_FOLGA + cm.BORDA_PAR)), n(cm.TECA_ESP)), 'a espessura é derivada: borda − web − fundo'),
    ]

    vedacao = [
        ('Aro em U, seção', '%s × %s mm, perna %s' % (n(cm.ARO_W), n(cm.ARO_H), n(cm.ARO_PAR)), 'silicone extrudado, não moldado'),
        ('Compressão radial', '%s mm/lado' % n(cm.ARO_COMP), 'contra a parede da boca'),
        ('Vão do U (livre)', '%s mm' % n(cm.ARO_VAO), 'aperta %s na lingueta de %s' % (n(cm.ARO_GRIP), n(cm.LING_T))),
        ('Bolsa do U', '%s × %s mm' % (n(cm.ARO_BOLSA), n(cm.ARO_BOLSA_H)), 'recebe a farpa: o silicone RELAXA'),
        ('Corda da teca', 'Ø%s em friso de %s' % (n(cm.TECA_CORDA), n(cm.TECA_FRISO)), 'sobra %s do friso' % n(cm.TECA_SOB)),
    ]

    bocal = [
        ('Furo, no aro', '%s × %s mm, R%s' % (n(cb.GARG_L, 1), n(cb.GARG_W, 1), n(cb.GARG_R, 1)), 'estádio, não retângulo'),
        ('Colar', 'sobe %s mm do deck, parede %s' % (n(cb.GARG_H), n(cb.GARG_PAR)), 'aro em %s' % n(cb.Z_COL)),
        ('Cone do furo / saída externa', '%s° / %s° por face' % (n(cb.GARG_CONE, 1), n(cb.COLAR_SAI, 1)), 'passagem no pé: %s mm²' % n(g['area_pe'], 0)),
        ('ARESTA EXTERNA DO ARO', 'VIVA, sem raio', 'de propósito: gota só se solta de aresta'),
        None,
        ('Fecho — saia', 'desce %s mm, parede %s, folga %s' % (n(cb.FECHO_SAIA), n(cb.FECHO_PAR), n(cb.FECHO_FOLGA)), 'é a altura e é a pega'),
        ('Fecho — plug', 'desce %s mm, cone %s°/face, parede %s' % (n(cb.PLUG_H), n(cb.PLUG_CONE, 1), n(cb.PLUG_PAR)), 'folga %s/lado no aro' % n(cb.PLUG_BOCA)),
        ('Banda de vedação', '%s mm' % n(g['banda']), 'aperta até %s mm/lado no fim' % n(g['interf'], 3)),
        ('Fecho — domo', '%s mm sobre o aro plano, corrida %s' % (n(cb.FECHO_DOMO), n(cb.FECHO_RUN, 1)), 'OCO: o teto acompanha a curva'),
        ('Casca do fecho', '%s mm em qualquer corte' % n(cb.FECHO_TOPO), 'abre para baixo em TODO ponto'),
    ]

    rotulo = [
        ('Janela do rótulo', 'de z=0 até o dente, em %s mm' % n(L4['zd'], 1), 'acima do dente a parede dá um passo para fora'),
        ('Lâmina do 2,4 L', 'altura %s mm' % n(L4['s'], 1), 'com %s mm de margem em cima e embaixo' % n(cr.MARG_B, 1)),
        ('Comprimento, borda de cima', '%s mm' % n(L4['P1'], 1), ''),
        ('Comprimento, borda de baixo', '%s mm' % n(L4['P0'], 1), 'diferença de %s mm — NÃO é retângulo' % n(L4['dP'], 1)),
        ('Corte', 'setor de coroa, R%s a R%s, %s°' % (n(L4['rho0'], 0), n(L4['rho1'], 0), n(L4['ang'], 2)), 'o ângulo é 2π·tan(saída), igual nos quatro'),
        ('Painéis de face plana', '%s e %s mm de largura' % (n(L4['reto_l']), n(L4['reto_w'])), 'RETÂNGULOS EXATOS, iguais nos quatro tamanhos'),
    ]

    caixa = [
        ('Caixa master Natura/Avon', '%s × %s × %s mm externas' % (n(cm.CX_EXT, 0), n(cm.CY_EXT, 0), n(cm.CZ_EXT, 0)), 'chapa estimada em %s mm/lado (onda dupla)' % n(cm.CHAPA, 1)),
        ('Vão interno', '%s × %s × %s mm' % (n(cm.CX_EXT - 2 * cm.CHAPA, 0), n(cm.CY_EXT - 2 * cm.CHAPA, 0), n(cm.CZ_EXT - 2 * cm.CHAPA, 0)), ''),
        ('Arranjo', '%d × %d × %d = %d módulos' % (cm.NX, cm.NY, cm.SMOD, cm.NX * cm.NY * cm.SMOD), '18,0 L por caixa'),
        ('Folga de manuseio', '%s mm por eixo' % n(cm.FOLGA_CX, 1), 'sobra nos três eixos: zero'),
        ('Tolerância da chapa', 'folga = 14 − 2 × chapa', 'em 7,0 mm/lado a folga some; acima disso não cabe'),
    ]

    sec = lambda t, sub, rows: (
        '<section><h2>%s</h2><p class="sub">%s</p>'
        '<table><thead><tr><th>Cota</th><th>Valor</th><th>Observação</th></tr></thead>'
        '<tbody>%s</tbody></table></section>' % (t, sub, linhas_tabela(rows)))

    return (
      '<div class="folha">'
      '<h1>Folha de cotas</h1>'
      '<p class="lede">Revisão %d. Todas as cotas saem dos módulos de cálculo do projeto '
      '(<code>calculo-modular.py</code>, <code>calculo-bocal.py</code>, <code>calculo-rotulo.py</code>) '
      'e são as mesmas que o 3D acima desenha. Medidas em mm.</p>'

      '<div class="aviso"><h3>Leia antes de modelar: o raio de canto não é constante</h3>'
      '<p>Deslocar a seção para dentro em <b>d</b> tira <b>d</b> de cada lado <b>e tira d do raio</b>. '
      'A borda tem R%s; o corpo reto, que está %s mm para dentro dela, tem R%s; o fundo do 2,4 L '
      'tem R%s. Quem modelar R%s em tudo erra o corpo, o fundo e a lâmina do rótulo. '
      'A regra no código é <code>raio(L) = R_EXT + (L − COLAR_L) / 2</code>.</p></div>'

      '<div class="aviso"><h3>O que NÃO está na malha, de propósito</h3>'
      '<ul>'
      '<li><b>A fenda das travas.</b> Na peça injetada cada trava é recortada por uma fenda de ~1 mm '
      'nos três lados livres. No STL ela aparece colada no deck, para fundir no fatiador.</li>'
      '<li><b>A dobradiça viva do fecho do bocal.</b> O fecho é o mesmo tiro da tampa, ligado atrás '
      'por dobradiça viva — ela é detalhe de CAD e de molde, não de geometria.</li>'
      '<li><b>O ponto de injeção e a linha de fechamento.</b> Ainda não definidos. A lâmina do rótulo '
      'IML não pode cruzar nenhum dos dois.</li>'
      '<li><b>O fecho está desenhado FECHADO</b>, e as malhas se sobrepõem onde o plug aperta. '
      'A sobreposição é a interferência de vedação, não erro de modelagem.</li>'
      '</ul></div>'

      '%s%s%s%s%s%s'

      '<div class="aviso"><h3>A pergunta que o protótipo tem de responder</h3>'
      '<p>A boca ovaliza o bastante para soltar o aro em U? O vão curto dela é %s mm, e a revisão 15 '
      'o aumentou de 84,3 — o painel ficou <b>1,34× mais flexível</b>. É o risco aberto do projeto, '
      'e nenhuma revisão foi prototipada ainda.</p></div>'
      '</div>'
    ) % (15, n(cm.R_EXT, 1), n(cm.DENTE), n(cm.raio(p0['corpo_l'], p0['colar_l'])),
         n(cm.raio(P[3]['base_ext'], p0['colar_l'])), n(cm.R_EXT, 1),
         sec('Corpo', 'O pote. Seção constante do dente ao fundo, que é o que o IML exige.', corpo),
         sec('Tampa de PP', 'A tampa simples, com as duas travas e as lombadas.', tampa),
         sec('Vedação', 'Três perfis extrudados. Nenhum deles é moldado.', vedacao),
         sec('Tampa de bocal e fecho', 'A terceira tampa. Esta versão NÃO empilha.', bocal),
         sec('Rótulo IML', 'A lâmina, para o fornecedor de rótulo.', rotulo),
         sec('Caixa master', 'Foi ela que definiu o footprint e o passo na revisão 15.', caixa),
         n(p0['colar_w']))


CSS = """
  .folha{max-width:980px;margin:46px auto 0;padding:0 20px 60px;}
  .folha h1{font-family:"Barlow Condensed",sans-serif;font-weight:700;font-size:38px;
    text-transform:uppercase;letter-spacing:.01em;margin:0 0 10px;}
  .folha .lede{font-size:14.5px;color:var(--muted);line-height:1.6;margin:0 0 26px;max-width:72ch;}
  .folha section{margin-top:34px;}
  .folha h2{font-family:"Barlow Condensed",sans-serif;font-weight:700;font-size:23px;
    text-transform:uppercase;letter-spacing:.02em;margin:0 0 4px;
    padding-bottom:7px;border-bottom:2px solid var(--ink);}
  .folha .sub{font-size:13px;color:var(--muted);margin:0 0 14px;}
  .folha table{width:100%;border-collapse:collapse;font-size:13px;}
  .folha th{text-align:left;font-family:"IBM Plex Mono",monospace;font-size:10.5px;
    text-transform:uppercase;letter-spacing:.09em;color:var(--muted);
    padding:0 10px 7px 0;border-bottom:1px solid var(--line);font-weight:400;}
  .folha td{padding:7px 10px 7px 0;border-bottom:1px solid var(--line);vertical-align:top;}
  .folha td.k{width:34%;}
  .folha td.v{width:30%;font-family:"IBM Plex Mono",monospace;font-weight:500;}
  .folha td.n{color:var(--muted);font-size:12.5px;}
  .folha tr.sep td{border-bottom:0;padding:5px 0;}
  .folha .aviso{margin-top:26px;padding:16px 18px;border:1px solid var(--cota);
    border-radius:6px;background:color-mix(in srgb,var(--cota) 6%,transparent);}
  .folha .aviso h3{font-family:"Barlow Condensed",sans-serif;font-weight:700;font-size:17px;
    text-transform:uppercase;letter-spacing:.02em;margin:0 0 7px;color:var(--cota);}
  .folha .aviso p,.folha .aviso li{font-size:13.5px;line-height:1.6;margin:0 0 6px;}
  .folha .aviso ul{margin:0;padding-left:18px;}
  @media print{
    .barra,.palco,.cotas{display:none !important;}
    .folha{margin-top:0;} .folha section{break-inside:avoid;}
  }
"""


def main():
    if not os.path.exists(LIB):
        sys.exit('falta vendor/three.min.js - baixe r128 do cdnjs antes de rodar')
    doc = open(FONTE, encoding='utf-8').read()
    lib = open(LIB, encoding='utf-8').read()
    if CDN not in doc:
        sys.exit('o <script src> do three.js mudou no visualizador - ajuste CDN aqui')
    if '</script>' in lib:
        sys.exit('a lib contem </script> e fecharia a tag antes da hora')

    # TODA troca tem de acertar. A primeira versao usava replace() solto e a
    # ancora da folha tinha uma linha em branco que eu nao previ: o replace nao
    # casou, nao reclamou, e o arquivo saiu sem a folha de cotas - que e o
    # motivo de ele existir. Troca silenciosa e pior que erro.
    def troca(a, b, oque):
        nonlocal doc
        if a not in doc:
            sys.exit('nao achei no visualizador: %s' % oque)
        doc = doc.replace(a, b, 1)

    troca(CDN, '<script>/* three.js r128 - MIT - '
               'https://github.com/mrdoob/three.js */\n' + lib + '\n</script>',
          'o <script src> do three.js')
    troca('  .erro{padding:40px 20px;', CSS + '  .erro{padding:40px 20px;',
          'o ponto de entrada do CSS')
    troca('  </footer>\n</div>', '  </footer>\n</div>\n' + folha(),
          'o fim do corpo da pagina, onde a folha de cotas entra')
    troca('<title>', '<title>Projeto 115 · ', 'o titulo')
    open(SAIDA, 'w', encoding='utf-8').write(doc)

    for marca in ('Folha de cotas', 'o raio de canto não é constante',
                  'NÃO está na malha', 'Caixa master'):
        if marca not in doc:
            sys.exit('a folha saiu incompleta: falta "%s"' % marca)

    kb = os.path.getsize(SAIDA) / 1024
    print('projeto-potes-modulares.html  %.0f kB  (three.js embutido: %.0f kB)'
          % (kb, len(lib) / 1024))
    print('abre com dois cliques, sem internet, sem instalar nada.')


if __name__ == '__main__':
    main()
