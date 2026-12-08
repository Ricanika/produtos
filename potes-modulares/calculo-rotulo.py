#!/usr/bin/env python3
"""
A LAMINA DO ROTULO IML - onde ela cabe, e que forma ela tem.

O corpo tem 0,5 graus de saida por lado, entao o perimetro MUDA com a altura:
a lamina de uma volta completa nao e um retangulo, e um setor de coroa. Cortar
retangulo no perimetro medio deixa 6,3 mm faltando em cima e 6,3 sobrando
embaixo no 2,4 L - o bastante para enrugar de um lado e abrir fenda do outro.

O ACHADO QUE SIMPLIFICA TUDO
  O trecho RETO de cada face nao muda com a altura. Deslocar a secao para
  dentro em d tira 2d do lado E tira d do raio, logo (L - 2R) fica constante.
  Toda a variacao de perimetro - os 12,6 mm do 2,4 L - vive nos QUATRO CANTOS,
  e o angulo que a lamina abre e 2*pi*tan(saida) = 3,14 graus, igual nos quatro
  tamanhos, porque depende so da saida.
  Consequencia pratica: painel colado numa face plana e RETANGULO EXATO, sem
  conicidade nenhuma. Quem precisa de setor de coroa e so a lamina de volta
  inteira.

A JANELA
  Em baixo: a aresta do fundo, em z = 0. Em cima: o DENTE, em z = H - 8,00,
  onde a parede da um passo de 3,18 mm para FORA - a lamina tem de parar antes
  dele. Entre os dois a secao e constante em forma, so escalada.

Uso:  python3 calculo-rotulo.py [margem_baixo] [margem_alto]
"""
import importlib.util, math, os, sys

_BASE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('cm', os.path.join(_BASE, 'calculo-modular.py'))
cm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cm)

COLAR_L = cm.footprint()
CORPO_L = COLAR_L - 2 * cm.DENTE               # face externa da parede reta, no dente
DLW = COLAR_L - COLAR_L / cm.ASP
ESP_IML = 0.070                                # espessura tipica da lamina de PP

MARG_B = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
MARG_A = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0


def secao(n, z):
    """Secao externa do corpo na altura z: L, W, raio de canto, perimetro."""
    zd = n * cm.M + cm.BASE_T - cm.BORDA_H
    L = CORPO_L - 2 * (zd - z) * cm.T
    W = L - DLW
    R = cm.raio(L, COLAR_L)
    return L, W, R, cm.perim(L, W, R)


def lamina(n):
    H = n * cm.M + cm.BASE_T
    zd = H - cm.BORDA_H                        # o dente: teto da janela
    z0, z1 = MARG_B, zd - MARG_A
    h = z1 - z0
    L0, W0, R0, P0 = secao(n, z0)
    L1, W1, R1, P1 = secao(n, z1)
    # a lamina deita na parede INCLINADA, entao a altura dela e a altura inclinada
    s = h / math.cos(math.radians(cm.SAIDA))
    dP = P1 - P0
    # desenvolvimento plano: setor de coroa. O angulo sai so da saida:
    # dP = 2*pi*d e d = h*tan(saida), logo dP/s = 2*pi*tan(saida)*cos(saida)
    rho0 = s * P0 / dP
    rho1 = rho0 + s
    ang = dP / s                                               # radianos
    flecha0 = rho0 * (1 - math.cos(P0 / (2 * rho0)))           # quanto a borda arqueia
    flecha1 = rho1 * (1 - math.cos(P1 / (2 * rho1)))
    area = (ang / 2) * (rho1 ** 2 - rho0 ** 2)
    return dict(H=H, zd=zd, z0=z0, z1=z1, h=h, s=s, P0=P0, P1=P1, dP=dP,
                L0=L0, W0=W0, R0=R0, L1=L1, W1=W1, R1=R1,
                rho0=rho0, rho1=rho1, ang=math.degrees(ang),
                flecha0=flecha0, flecha1=flecha1, area=area,
                reto_l=L0 - 2 * R0, reto_w=W0 - 2 * R0,
                conic_dim=(L1 - L0) / L1, conic_per=dP / P1,
                arco_canto0=math.pi * R0 / 2, arco_canto1=math.pi * R1 / 2)


def main():
    print('=' * 86)
    print('LAMINA DE ROTULO IML - margem de %.1f mm embaixo e %.1f mm sob o dente'
          % (MARG_B, MARG_A))
    print('=' * 86)
    print('Corpo com %.2f°/lado de saida. Borda externa %.2f, parede reta %.2f no dente.'
          % (cm.SAIDA, COLAR_L, CORPO_L))
    print('O angulo que a lamina abre e 2*pi*tan(%.2f°) = %.2f° nos QUATRO tamanhos:'
          % (cm.SAIDA, math.degrees(2 * math.pi * cm.T * math.cos(math.radians(cm.SAIDA)))))
    print('ele depende so da saida, nao da altura do pote.')
    print('Janela: da aresta do fundo (z=0) ate o DENTE, que da um passo de %.2f mm'
          % cm.DENTE)
    print('para FORA - a lamina para antes dele.\n')

    for n, cap in ((4, '2,4 L'), (3, '1,8 L'), (2, '1,2 L'), (1, '600 ml')):
        d = lamina(n)
        print('--- %s | pote de %.0f mm | dente em %.0f | janela maxima %.1f mm ---'
              % (cap, d['H'], d['zd'], d['zd']))
        print('  ALTURA DA LAMINA ....... %.1f mm  (z = %.1f a %.1f)'
              % (d['s'], d['z0'], d['z1']))
        print('  COMPRIMENTO ............ %.1f mm na borda de CIMA'
              % d['P1'])
        print('                           %.1f mm na borda de BAIXO  (%.1f de diferenca)'
              % (d['P0'], d['dP']))
        print('  secao embaixo .......... %.2f x %.2f, canto R%.2f' % (d['L0'], d['W0'], d['R0']))
        print('  secao em cima .......... %.2f x %.2f, canto R%.2f' % (d['L1'], d['W1'], d['R1']))
        print('  conicidade na janela ... %.2f%% na cota, %.2f%% no perimetro '
              '(limite do projeto: 3%%)' % (100 * d['conic_dim'], 100 * d['conic_per']))
        print('  CORTE: setor de coroa, raio interno %.0f mm, externo %.0f, angulo %.2f°'
              % (d['rho0'], d['rho1'], d['ang']))
        print('         cada borda horizontal ARQUEIA %.1f mm do meio para as pontas'
              % d['flecha1'])
        print('  area ................... %.0f cm2 = %.4f m2 por rotulo'
              % (d['area'] / 100, d['area'] / 1e6))
        print('  se cortar RETANGULO no perimetro medio (%.1f): falta %.1f mm em cima'
              % ((d['P0'] + d['P1']) / 2, d['dP'] / 2))
        print('         e sobra %.1f embaixo - enruga de um lado e abre fenda do outro'
              % (d['dP'] / 2))
        print('  ALTERNATIVA EM PAINEIS: 2 de %.2f x %.1f e 2 de %.2f x %.1f,'
              % (d['reto_l'], d['s'], d['reto_w'], d['s']))
        print('         RETANGULOS EXATOS (L-2R nao muda com a altura). Deixa os quatro')
        print('         cantos nus: %.1f mm de arco embaixo, %.1f em cima.'
              % (d['arco_canto0'], d['arco_canto1']))
        print()

    d = lamina(4)
    print('O QUE O MOLDE E A INJECAO SENTEM (no 2,4 L, o critico)')
    print('  A lamina ENTRA NA PAREDE: com %.3f mm de rotulo e parede total de %.2f,'
          % (ESP_IML, cm.WALL[4]))
    print('  o PP escoa em %.2f mm, nao %.2f. O L/t sobe de %.0f para %.0f.'
          % (cm.WALL[4] - ESP_IML, cm.WALL[4],
             (d['H'] + CORPO_L / 2) / cm.WALL[4],
             (d['H'] + CORPO_L / 2) / (cm.WALL[4] - ESP_IML)))
    print('  E o rotulo ISOLA a face da cavidade: aquele lado esfria mais devagar,')
    print('  o que puxa a peca para o lado nao rotulado. Com volta inteira isso se')
    print('  equilibra; com painel so na frente, nao.')
    print('  O canto de BAIXO e o aperto: R%.2f mm, contra R%.2f em cima. A lamina'
          % (d['R0'], d['R1']))
    print('  de PP dobra nesse raio sem reclamar; segurar por VACUO em raio menor que')
    print('  5 mm e onde ela levanta e vinca. Se houver problema de canto, e na base.')
    print('  Nao definido no projeto: POSICAO DO PONTO DE INJECAO e a linha de')
    print('  fechamento. A lamina nao pode cruzar nenhuma das duas.')


if __name__ == '__main__':
    main()
