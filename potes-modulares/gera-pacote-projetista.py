#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Monta o .zip que vai para o projetista.

Um arquivo so, para mandar de uma vez: o HTML autossuficiente (que ja carrega
o three.js por dentro, sem internet), as dez malhas em STL e um LEIA-ME.

O LEIA-ME nao e escrito a mao. Todo numero dele sai dos modulos de calculo ou
e MEDIDO nos STL que entram no pacote - a mesma regra do resto do projeto: o
numero digitado em documento diverge na revisao seguinte, o numero derivado
nao. Os pesos, em particular, vem do volume assinado de cada malha, entao
dizem respeito ao arquivo que o projetista vai abrir, nao a uma conta
paralela.
"""

import datetime
import os
import re
import struct
import subprocess
import sys
import zipfile

sys.dont_write_bytecode = True
_BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _BASE)

import importlib.util


def _mod(nome, arq):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(_BASE, arq))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


cm = _mod('calculo_modular', 'calculo-modular.py')
cb = _mod('calculo_bocal', 'calculo-bocal.py')
cr = _mod('calculo_rotulo', 'calculo-rotulo.py')

REV = 15
PASTA = 'projeto-115-potes-modulares'
HTML = 'projeto-potes-modulares.html'
ZIP = 'projeto-115-potes-modulares.zip'

# peca -> (material, densidade g/mm3, uma linha do que e)
PECAS = [
    ('pote-600',    'PP', cm.RHO_PP,   'corpo de 1 modulo  -  600 ml'),
    ('pote-1200',   'PP', cm.RHO_PP,   'corpo de 2 modulos - 1200 ml'),
    ('pote-1800',   'PP', cm.RHO_PP,   'corpo de 3 modulos - 1800 ml'),
    ('pote-2400',   'PP', cm.RHO_PP,   'corpo de 4 modulos - 2400 ml'),
    ('tampa-pp',    'PP', cm.RHO_PP,   'tampa simples em PP, com as lombadas por baixo'),
    ('tampa-teca',  'teca', cm.RHO_TECA, 'placa de teca que pousa no degrau interno'),
    ('tampa-bocal', 'PP', cm.RHO_PP,   'tampa com bocal (o furo de servir)'),
    ('fecho-bocal', 'PP', cm.RHO_PP,   'tampinha do bocal, com plug conico e saia'),
    ('aro-u',       'silicone', cm.RHO_SIL, 'perfil em U, extrudado, calca na lingueta da tampa'),
    ('corda-teca',  'silicone', cm.RHO_SIL, 'cordao que veda a placa de teca no friso'),
]


def le_stl(caminho):
    """Volume assinado (mm3) e caixa envolvente de um STL binario."""
    with open(caminho, 'rb') as f:
        dados = f.read()
    n = struct.unpack('<I', dados[80:84])[0]
    if len(dados) != 84 + 50 * n:
        sys.exit('STL com tamanho inesperado: %s' % caminho)
    vol = 0.0
    lo = [1e9] * 3
    hi = [-1e9] * 3
    for i in range(n):
        o = 84 + 50 * i + 12
        v = struct.unpack('<9f', dados[o:o + 36])
        a, b, c = v[0:3], v[3:6], v[6:9]
        vol += (a[0] * (b[1] * c[2] - b[2] * c[1])
                - a[1] * (b[0] * c[2] - b[2] * c[0])
                + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6.0
        for p in (a, b, c):
            for k in range(3):
                lo[k] = min(lo[k], p[k])
                hi[k] = max(hi[k], p[k])
    return vol, [hi[k] - lo[k] for k in range(3)], n


def garante_html():
    """O HTML e artefato de build: se faltar ou estiver velho, refaz."""
    alvo = os.path.join(_BASE, HTML)
    fonte = os.path.join(_BASE, 'visualizador-3d.html')
    if not os.path.exists(alvo) or os.path.getmtime(alvo) < os.path.getmtime(fonte):
        print('  (refazendo %s)' % HTML)
        r = subprocess.run([sys.executable, os.path.join(_BASE, 'gera-html-projetista.py')],
                           cwd=_BASE)
        if r.returncode != 0:
            sys.exit('gera-html-projetista.py falhou')
    return alvo


def leia_me(medidas):
    potes = cm.linha(cm.footprint())
    lam = cr.lamina(4)
    hoje = datetime.date.today().strftime('%d/%m/%Y')
    L = []
    w = L.append

    w('PROJETO 115  -  POTES RETANGULARES MODULARES EM PP')
    w('Nitron  -  revisao %d  -  %s' % (REV, hoje))
    w('=' * 70)
    w('')
    w('Uma linha de quatro potes que empilham em escada e dividem a mesma')
    w('tampa. O que amarra tudo e um passo unico de %.2f mm: a altura de' % cm.M)
    w('qualquer pilha e  S x %.2f + %.2f,  onde S e a soma dos modulos.' % (cm.M, cm.BASE_T))
    w('Por isso um pote de 4, dois de 2 ou quatro de 1 terminam na MESMA')
    w('altura - e por isso a caixa master fecha com qualquer mistura.')
    w('')
    w('')
    w('1. O QUE TEM NESTE PACOTE')
    w('-' * 70)
    w('')
    w('  %s' % HTML)
    w('      Abra com dois cliques, em qualquer navegador. Nao precisa de')
    w('      internet nem de instalar nada: o three.js vai inteiro dentro do')
    w('      arquivo. Tem as cinco vistas (a linha, a pilha, o encaixe, o')
    w('      corte e a caixa master), o botao de cotas desenhadas dentro do')
    w('      3D, e a folha de cotas escrita embaixo do visualizador.')
    w('')
    w('  stl/')
    w('      As dez malhas. Milimetro, STL binario, Z para cima, origem no')
    w('      centro da peca em X e Y e no plano de apoio em Z.')
    w('')
    w('')
    w('2. AS PECAS, MEDIDAS NA MALHA QUE VAI JUNTO')
    w('-' * 70)
    w('')
    w('  (X x Y x Z e a caixa envolvente da malha, no eixo em que ela vem)')
    w('')
    w('  arquivo          material   X x Y x Z (mm)          volume    peso')
    w('  ' + '-' * 66)
    for nome, mat, rho, _ in PECAS:
        vol, bb, _n = medidas[nome]
        w('  %-16s %-10s %6.2f x %5.2f x %6.2f %7.2f cm3 %6.1f g'
          % (nome + '.stl', mat, bb[0], bb[1], bb[2], vol / 1e3, vol * rho))
    w('')
    for nome, _mat, _rho, texto in PECAS:
        w('  %-16s %s' % (nome, texto))
    w('')
    w('  O peso sai do volume assinado da propria malha vezes a densidade')
    w('  (PP %.3f, silicone %.3f, teca %.3f g/cm3). Nao inclui ponto de'
      % (cm.RHO_PP * 1e3, cm.RHO_SIL * 1e3, cm.RHO_TECA * 1e3))
    w('  injecao nem canal.')
    w('')
    w('')
    w('3. A ESCADA')
    w('-' * 70)
    w('')
    w('  pote     modulos   altura    capacidade   parede   piso elevado')
    w('  ' + '-' * 60)
    for p in potes:
        w('  %4d ml %5d     %6.2f mm %7.0f ml    %4.2f mm   %5.2f mm'
          % (p['cap'], p['n'], p['H'], p['vol'], p['w'], p['elev']))
    w('')
    w('  O piso elevado nao e enfeite: com o passo, a borda e a saida')
    w('  travados pela caixa, ele e o unico grau de liberdade que sobra')
    w('  para a capacidade fechar em numero redondo.')
    w('')
    w('')
    w('4. AS COTAS QUE MANDAM')
    w('-' * 70)
    w('')
    w('  medida maxima do corpo (face externa da borda) %8.2f x %.2f mm'
      % (cm.COLAR_L, cm.COLAR_W))
    w('  corpo reto, abaixo do dente                    %8.2f x %.2f mm'
      % (potes[0]['corpo_l'], potes[0]['corpo_w']))
    w('  boca (furo no plano do topo)                   %8.2f mm' % potes[0]['boca'])
    w('  altura da borda, do topo ate o dente           %8.2f mm' % cm.BORDA_H)
    w('  avanco do dente, por face                      %8.2f mm' % cm.DENTE)
    w('  espessura do fundo (igual nos quatro)          %8.2f mm' % cm.BASE_T)
    w('  saida de extracao do corpo, por face           %8.2f graus' % cm.SAIDA)
    w('  raio de canto externo, no topo da borda        %8.2f mm' % cm.R_EXT)
    w('  medida externa da tampa (aba)                  %8.2f mm' % (cm.COLAR_L + 2 * cm.TRAVA_FOLGA))
    w('  altura do colar do bocal, acima do deck        %8.2f mm' % cb.GARG_H)
    w('  saia do fecho do bocal                         %8.2f mm' % cb.FECHO_SAIA)
    w('')
    w('')
    w('5. ATENCAO: O RAIO DE CANTO NAO E CONSTANTE')
    w('-' * 70)
    w('')
    w('  Deslocar um retangulo arredondado para DENTRO em d tira d de cada')
    w('  lado e tira d TAMBEM DO RAIO. Entao o raio de cada secao vale')
    w('')
    w('      raio(L) = %.2f + (L - %.2f) / 2' % (cm.R_EXT, cm.COLAR_L))
    w('')
    w('  Na pratica: nao modele com um raio so. Se voce puxar o corpo com')
    w('  raio constante, a parede fica mais grossa no canto e mais fina no')
    w('  meio do lado, e a saida deixa de ser %.2f graus no canto.' % cm.SAIDA)
    w('')
    w('  O lado bom dessa regra: L - 2 x raio NAO MUDA com a altura. Por')
    w('  isso o painel plano da face e um retangulo exato em qualquer')
    w('  secao, o que e o que deixa o rotulo IML fechar.')
    w('')
    w('')
    w('6. O QUE NAO ESTA NA MALHA, DE PROPOSITO')
    w('-' * 70)
    w('')
    w('  - a fenda das travas da tampa e a dobradica viva do fecho do')
    w('    bocal. Sao detalhe de molde, e o 3D ficaria ilegivel com eles.')
    w('  - ponto de injecao e linha de fechamento. Sao decisao sua, e')
    w('    precisam sair antes de fechar a arte do rotulo: a lamina IML')
    w('    nao pode cruzar nenhum dos dois.')
    w('  - contracao. A malha esta na medida da PECA FRIA. O molde')
    w('    precisa do seu fator para o PP que voce usa.')
    w('  - texto, logo, marca de reciclagem e datador.')
    w('  - alivios de canto, postico, refrigeracao e extracao.')
    w('  - o perfil de silicone (aro-u, corda-teca) e extrudado, nao')
    w('    injetado: o STL e so a secao varrida, para conferir o encaixe.')
    w('')
    w('')
    w('7. CAIXA MASTER (Natura / Avon)')
    w('-' * 70)
    w('')
    w('  caixa, medidas EXTERNAS      %.0f x %.1f x %.1f cm'
      % (cm.CX_EXT / 10, cm.CY_EXT / 10, cm.CZ_EXT / 10))
    w('  chapa considerada (onda dupla) %.2f mm por lado' % cm.CHAPA)
    w('  vao interno util             %.1f x %.1f x %.1f mm'
      % (cm.UTIL_X, cm.UTIL_Y, cm.UTIL_Z))
    w('  arranjo                      %d x %d posicoes no piso x %d modulos'
      % (cm.NX, cm.NY, cm.SMOD))
    w('  sobra                        0,00 mm em X, Y e Z')
    w('')
    w('  Sao %d modulos de 600 ml, ou seja %.1f L. Como toda pilha fecha em'
      % (cm.NX * cm.NY * cm.SMOD, cm.NX * cm.NY * cm.SMOD * 0.6))
    w('  S x %.2f + %.2f, QUALQUER mistura fecha a caixa exata: seis de 2400,'
      % (cm.M, cm.BASE_T))
    w('  ou um 1800 + um 1200 por coluna, ou trinta de 600.')
    w('')
    w('  A caixa e quem define a borda do produto, e nao o contrario: foi')
    w('  dela que sairam o passo de %.2f e a borda de %.2f mm. Se a chapa' % (cm.M, cm.COLAR_L))
    w('  do fornecedor mudar, a folga de manuseio muda junto, pela conta')
    w('  folga = 14 - 2 x chapa (igual nos tres eixos). Ate 6,5 mm ainda')
    w('  cabe; em 7,0 a folga zera; em 7,5 nao entra mais.')
    w('')
    w('')
    w('8. ROTULO IML, NO POTE DE 2400 ml')
    w('-' * 70)
    w('')
    w('  altura da lamina (medida na parede inclinada) %6.1f mm' % lam['s'])
    w('  comprimento da borda de BAIXO                %6.1f mm' % lam['P0'])
    w('  comprimento da borda de CIMA                 %6.1f mm' % lam['P1'])
    w('  janela livre: de z = %.1f a z = %.1f  (o dente esta em z = %.1f,'
      % (lam['z0'], lam['z1'], lam['zd']))
    w('  com %.1f mm de margem em cima e %.1f embaixo)' % (cr.MARG_A, cr.MARG_B))
    w('')
    w('  A lamina NAO E UM RETANGULO. Como a parede abre %.2f grau por face,'
      % cm.SAIDA)
    w('  o perimetro cresce com a altura (%.1f mm de diferenca, %.2f%%), entao'
      % (lam['dP'], lam['conic_per'] * 100))
    w('  o desenvolvimento plano e um SETOR DE COROA:')
    w('      raio interno %.0f mm, raio externo %.0f mm, angulo %.2f graus.'
      % (lam['rho0'], lam['rho1'], lam['ang']))
    w('  O angulo e o MESMO nos quatro tamanhos, porque so depende da saida:')
    w('  2 x pi x tan(%.2f graus). Muda so o raio.' % cm.SAIDA)
    w('')
    w('  Painel plano disponivel na face (onde cabe texto sem distorcer):')
    w('      lado comprido %.2f mm, lado curto %.2f mm.'
      % (lam['reto_l'], lam['reto_w']))
    w('')
    w('')
    w('9. O QUE AINDA ESTA EM ABERTO')
    w('-' * 70)
    w('')
    w('  - o prototipo precisa responder se a boca ovaliza o bastante')
    w('    para soltar o aro em U. O vao curto cresceu nesta revisao')
    w('    (%.1f mm), o que deixa o painel mais flexivel que antes.' % cm.COLAR_W)
    w('  - ponto de injecao e linha de fechamento (item 6).')
    w('  - o fator de contracao do PP escolhido.')
    w('')
    w('Duvida em qualquer cota: ela esta tambem na folha de cotas no pe do')
    w('HTML, e la ela vem do mesmo calculo que gerou as malhas.')
    w('')
    # o projeto inteiro escreve numero com virgula; o %f do Python nao.
    return re.sub(r'(?<=\d)\.(?=\d)', ',', '\n'.join(L) + '\n')


def main():
    print('PACOTE DO PROJETISTA  -  revisao %d' % REV)
    print()

    html = garante_html()
    stl = []
    for nome, _m, _r, _t in PECAS:
        c = os.path.join(_BASE, 'stl', nome + '.stl')
        if not os.path.exists(c):
            sys.exit('falta %s - rode gera-3d.py' % c)
        stl.append((nome, c))

    print('  medindo as malhas...')
    medidas = {}
    for nome, c in stl:
        medidas[nome] = le_stl(c)
        vol, bb, n = medidas[nome]
        if vol <= 0:
            sys.exit('volume nao positivo em %s - malha virada?' % nome)
        print('    %-14s %6d tri  %8.2f cm3' % (nome, n, vol / 1e3))

    texto = leia_me(medidas)
    alvo = os.path.join(_BASE, ZIP)
    with zipfile.ZipFile(alvo, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.writestr(PASTA + '/LEIA-ME.txt', texto.encode('utf-8-sig'))
        z.write(html, PASTA + '/' + HTML)
        for nome, c in stl:
            z.write(c, PASTA + '/stl/' + nome + '.stl')

    with zipfile.ZipFile(alvo) as z:
        bruto = sum(i.file_size for i in z.infolist())
        if len(z.infolist()) != len(PECAS) + 2:
            sys.exit('o zip saiu com %d arquivos' % len(z.infolist()))
        ruim = z.testzip()
        if ruim:
            sys.exit('zip corrompido em %s' % ruim)

    print()
    print('  LEIA-ME.txt            %7d bytes' % len(texto.encode('utf-8-sig')))
    print('  %-22s %7d bytes' % (HTML, os.path.getsize(html)))
    print('  stl/ (%d pecas)         %7d bytes'
          % (len(stl), sum(os.path.getsize(c) for _n, c in stl)))
    print('  ' + '-' * 38)
    print('  %-22s %7d bytes  (de %d, %.0f%%)'
          % (ZIP, os.path.getsize(alvo), bruto,
             100.0 * os.path.getsize(alvo) / bruto))
    print()
    print('PACOTE: OK')


if __name__ == '__main__':
    main()
