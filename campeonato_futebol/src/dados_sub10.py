"""Calendário e resultados iniciais do Troféu Distrital Coimbra Sub10 (1.ª fase).

Fonte: imagens das jornadas do Centro de Resultados da FPF, recolhidas em 2026-12-02.

Formato de cada jogo: (equipa_casa, equipa_fora, resultado)
  resultado:
    None                -> "Por jogar" (sem resultado conhecido)
    "1-0" / "0-0" / "0-1" -> resultado final (golos casa - golos fora)
    "adiado:AAAA-MM-DD" -> jogo adiado, com a nova data marcada
Os jogos que aparecem duplicados na FPF (original + reagendado) entram aqui uma só vez:
com o resultado final, se já foi jogado, ou como adiado com a data da repetição.
"""
from src.modelos import GestorCampeonato, Serie

SERIES = {
    "SÉRIE A": {
        "equipas": [
            "Aa Arganil", "Ad Lagares Beira", "Ad Nogueirense", "Ad Poiares",
            "Aer Góis", "Cd Lousanense", "Fc Oliveira Hospital", "Gd Moinhos",
            "Gd Tabuense", "Red School", "União Fc",
        ],
        "jornadas": {
            1: [
                ("União Fc", "Gd Moinhos", "0-0"),
                ("Gd Tabuense", "Ad Lagares Beira", "1-0"),
                ("Ad Poiares", "Aa Arganil", "0-1"),
                ("Red School", "Aer Góis", "1-0"),
                ("Cd Lousanense", "Fc Oliveira Hospital", "1-0"),
            ],
            2: [
                ("Ad Nogueirense", "Cd Lousanense", "0-1"),
                ("Fc Oliveira Hospital", "Gd Tabuense", "0-1"),
                ("Aer Góis", "União Fc", "0-1"),
                ("Ad Lagares Beira", "Ad Poiares", "0-1"),
                ("Aa Arganil", "Red School", "1-0"),
            ],
            3: [
                ("Gd Tabuense", "Ad Poiares", "0-1"),
                ("União Fc", "Aa Arganil", "0-1"),
                ("Cd Lousanense", "Gd Moinhos", "0-1"),
                ("Red School", "Ad Lagares Beira", "1-0"),
                ("Fc Oliveira Hospital", "Ad Nogueirense", "1-0"),
            ],
            4: [
                ("Ad Nogueirense", "Gd Tabuense", "0-1"),
                ("Ad Lagares Beira", "União Fc", "0-1"),
                ("Gd Moinhos", "Fc Oliveira Hospital", "1-0"),
                ("Ad Poiares", "Red School", "1-0"),
                ("Aer Góis", "Cd Lousanense", "0-1"),
            ],
            5: [
                ("Gd Tabuense", "Red School", "0-0"),
                ("Ad Nogueirense", "Gd Moinhos", "0-1"),
                ("Fc Oliveira Hospital", "Aer Góis", "1-0"),
                ("União Fc", "Ad Poiares", "0-1"),
                ("Cd Lousanense", "Aa Arganil", "0-0"),
            ],
            6: [
                ("Ad Lagares Beira", "Cd Lousanense", "0-1"),
                ("Gd Moinhos", "Gd Tabuense", "1-0"),
                ("Aa Arganil", "Fc Oliveira Hospital", "0-0"),
                ("Red School", "União Fc", "0-0"),
                ("Aer Góis", "Ad Nogueirense", "1-0"),
            ],
            7: [
                ("Gd Tabuense", "União Fc", "0-1"),
                ("Ad Nogueirense", "Aa Arganil", "1-0"),
                ("Cd Lousanense", "Ad Poiares", "1-0"),
                ("Fc Oliveira Hospital", "Ad Lagares Beira", "adiado:2026-12-01"),
                ("Gd Moinhos", "Aer Góis", "1-0"),
            ],
            8: [
                ("Aa Arganil", "Gd Moinhos", None),
                ("Ad Poiares", "Fc Oliveira Hospital", None),
                ("Red School", "Cd Lousanense", "0-1"),
                ("Aer Góis", "Gd Tabuense", "0-1"),
                ("Ad Lagares Beira", "Ad Nogueirense", None),
            ],
            9: [
                ("Ad Nogueirense", "Ad Poiares", None),
                ("Aer Góis", "Aa Arganil", None),
                ("Gd Moinhos", "Ad Lagares Beira", None),
                ("Fc Oliveira Hospital", "Red School", None),
                ("Cd Lousanense", "União Fc", None),
            ],
            10: [
                ("Ad Poiares", "Gd Moinhos", None),
                ("Red School", "Ad Nogueirense", None),
                ("Ad Lagares Beira", "Aer Góis", None),
                ("União Fc", "Fc Oliveira Hospital", None),
                ("Gd Tabuense", "Aa Arganil", None),
            ],
            11: [
                ("Cd Lousanense", "Gd Tabuense", None),
                ("Aa Arganil", "Ad Lagares Beira", None),
                ("Ad Nogueirense", "União Fc", None),
                ("Aer Góis", "Ad Poiares", None),
                ("Gd Moinhos", "Red School", None),
            ],
        },
    },
    "SÉRIE B": {
        "equipas": [
            "Académica Coimbra/Oaf", "Académica Coimbra/Sf", "Ad Briosa Talent", "Ad N10",
            "Ad Souselas", "Adc Adémia", "Esperança Ac", "Gr Vigor Mocidade",
            "Red Eagle", "União 1919",
        ],
        "jornadas": {
            1: [
                ("Ad Souselas", "Gr Vigor Mocidade", "1-0"),
                ("Académica Coimbra/Oaf", "Ad Briosa Talent", "1-0"),
                ("Académica Coimbra/Sf", "Ad N10", "0-1"),
                ("Adc Adémia", "União 1919", "1-0"),
            ],
            2: [
                ("Red Eagle", "Académica Coimbra/Oaf", "0-1"),
                ("Ad N10", "Ad Souselas", "0-1"),
                ("Ad Briosa Talent", "Académica Coimbra/Sf", "1-0"),
                ("Esperança Ac", "Adc Adémia", "0-1"),
            ],
            3: [
                ("Académica Coimbra/Oaf", "União 1919", "1-0"),
                ("Ad Souselas", "Ad Briosa Talent", "0-0"),
                ("Académica Coimbra/Sf", "Red Eagle", "0-0"),
                ("Gr Vigor Mocidade", "Ad N10", "0-1"),
            ],
            4: [
                ("Ad Briosa Talent", "Gr Vigor Mocidade", "1-0"),
                ("Red Eagle", "Ad Souselas", "0-0"),
                ("União 1919", "Académica Coimbra/Sf", "0-1"),
                ("Esperança Ac", "Académica Coimbra/Oaf", "1-0"),
            ],
            5: [
                ("Académica Coimbra/Sf", "Esperança Ac", "0-1"),
                ("Ad N10", "Ad Briosa Talent", "0-1"),
                ("Ad Souselas", "União 1919", "1-0"),
                ("Académica Coimbra/Oaf", "Adc Adémia", "1-0"),
                ("Gr Vigor Mocidade", "Red Eagle", "0-1"),
            ],
            6: [
                ("Red Eagle", "Ad N10", "0-1"),
                ("Esperança Ac", "Ad Souselas", "1-0"),
                ("Adc Adémia", "Académica Coimbra/Sf", "0-1"),
                ("União 1919", "Gr Vigor Mocidade", "1-0"),
            ],
            7: [
                ("Ad Souselas", "Adc Adémia", "0-1"),
                # Jogo interrompido na FPF (mostra 0-0 sem resultado final): fica por jogar.
                ("Ad N10", "União 1919", None),
                ("Gr Vigor Mocidade", "Esperança Ac", "0-1"),
                ("Ad Briosa Talent", "Red Eagle", "1-0"),
            ],
            8: [
                ("Adc Adémia", "Gr Vigor Mocidade", "1-0"),
                ("União 1919", "Ad Briosa Talent", "1-0"),
                ("Esperança Ac", "Ad N10", "1-0"),
                ("Académica Coimbra/Oaf", "Académica Coimbra/Sf", "1-0"),
            ],
            9: [
                ("Ad Briosa Talent", "Esperança Ac", None),
                ("Ad N10", "Adc Adémia", None),
                ("Ad Souselas", "Académica Coimbra/Oaf", None),
                ("Red Eagle", "União 1919", None),
            ],
            10: [
                ("Académica Coimbra/Oaf", "Gr Vigor Mocidade", None),
                ("Esperança Ac", "Red Eagle", None),
                ("Adc Adémia", "Ad Briosa Talent", None),
                ("Académica Coimbra/Sf", "Ad Souselas", None),
            ],
            11: [
                ("União 1919", "Esperança Ac", None),
                ("Red Eagle", "Adc Adémia", None),
                ("Gr Vigor Mocidade", "Académica Coimbra/Sf", None),
                ("Ad N10", "Académica Coimbra/Oaf", None),
            ],
        },
    },
    "SÉRIE C": {
        "equipas": [
            'Academia "Os Marialvas"', "Adcr Pereira", "Ançã Fc", "Ar Casaense",
            "Cf Os Marialvas", "Cl. Condeixa", "Febres Sc", "Núcleo Sporting Ançã",
            "Sc Povoense", "Sc Ribeirense",
        ],
        "jornadas": {
            1: [
                ('Academia "Os Marialvas"', "Sc Povoense", "1-0"),
                ("Núcleo Sporting Ançã", "Ar Casaense", "1-0"),
                ("Cl. Condeixa", "Febres Sc", "0-1"),
                ("Cf Os Marialvas", "Adcr Pereira", "1-0"),
            ],
            2: [
                ("Febres Sc", 'Academia "Os Marialvas"', "0-1"),
                ("Sc Povoense", "Cf Os Marialvas", "0-1"),
                ("Ançã Fc", "Cl. Condeixa", "1-0"),
                ("Adcr Pereira", "Núcleo Sporting Ançã", "0-1"),
            ],
            3: [
                ("Cl. Condeixa", "Sc Ribeirense", "0-0"),
                ("Febres Sc", "Ançã Fc", "1-0"),
                ("Núcleo Sporting Ançã", "Sc Povoense", "1-0"),
                ('Academia "Os Marialvas"', "Cf Os Marialvas", "1-0"),
            ],
            4: [
                ("Cf Os Marialvas", "Núcleo Sporting Ançã", "0-0"),
                ("Ar Casaense", "Cl. Condeixa", "0-0"),
                ("Sc Ribeirense", "Febres Sc", "0-1"),
                ("Ançã Fc", 'Academia "Os Marialvas"', "1-0"),
            ],
            5: [
                ("Cl. Condeixa", "Adcr Pereira", "0-1"),
                ("Febres Sc", "Ar Casaense", "0-1"),
                ("Ançã Fc", "Sc Ribeirense", "1-0"),
                ('Academia "Os Marialvas"', "Núcleo Sporting Ançã", "1-0"),
            ],
            6: [
                ("Adcr Pereira", "Febres Sc", "0-1"),
                ("Ar Casaense", "Ançã Fc", "0-1"),
                ("Sc Povoense", "Cl. Condeixa", "0-1"),
                ("Sc Ribeirense", 'Academia "Os Marialvas"', "0-1"),
            ],
            7: [
                # Cl. Condeixa x Cf Os Marialvas: adiado e jogado a 24 NOV (resultado final).
                ("Cl. Condeixa", "Cf Os Marialvas", "0-1"),
                ("Febres Sc", "Sc Povoense", "adiado:2026-12-09"),
                ("Ançã Fc", "Adcr Pereira", "1-0"),
                ("Sc Ribeirense", "Ar Casaense", "adiado:2026-12-03"),
            ],
            8: [
                ("Adcr Pereira", "Sc Ribeirense", None),
                ("Núcleo Sporting Ançã", "Cl. Condeixa", "1-0"),
                ("Ar Casaense", 'Academia "Os Marialvas"', "0-1"),
                ("Sc Povoense", "Ançã Fc", "0-1"),
                ("Cf Os Marialvas", "Febres Sc", "1-0"),
            ],
            9: [
                ("Sc Ribeirense", "Sc Povoense", None),
                ("Ançã Fc", "Cf Os Marialvas", None),
                ("Ar Casaense", "Adcr Pereira", None),
                ("Febres Sc", "Núcleo Sporting Ançã", None),
            ],
            10: [
                ("Sc Povoense", "Ar Casaense", None),
                ("Cf Os Marialvas", "Sc Ribeirense", None),
                ('Academia "Os Marialvas"', "Adcr Pereira", None),
                ("Núcleo Sporting Ançã", "Ançã Fc", None),
            ],
            11: [
                ("Cl. Condeixa", 'Academia "Os Marialvas"', None),
                ("Sc Ribeirense", "Núcleo Sporting Ançã", None),
                ("Ar Casaense", "Cf Os Marialvas", None),
                ("Adcr Pereira", "Sc Povoense", None),
            ],
        },
    },
    "SÉRIE D": {
        "equipas": [
            "Ac Montemorense", "Acr Seixo Mira", "Ad Ala-Arriba", "Cd Carapinheirense",
            "Cd Gambo", "Gc Figueirense", "Gd Cova-Gala", "Gd Maiorca",
            "Gd Os Águias", "Gd Pm - Touring 1970", "Naval 1893", "Ud Tocha",
        ],
        "jornadas": {
            1: [
                ("Ad Ala-Arriba", "Ac Montemorense", "1-0"),
                ("Gd Cova-Gala", "Acr Seixo Mira", "1-0"),
                ("Cd Carapinheirense", "Cd Gambo", "0-1"),
                ("Gd Pm - Touring 1970", "Gc Figueirense", "0-1"),
                ("Naval 1893", "Ud Tocha", "1-0"),
            ],
            2: [
                ("Acr Seixo Mira", "Cd Carapinheirense", "0-0"),
                ("Ud Tocha", "Gd Cova-Gala", "0-1"),
                ("Gd Os Águias", "Ad Ala-Arriba", "0-1"),
                ("Gc Figueirense", "Naval 1893", "0-0"),
                ("Ac Montemorense", "Gd Maiorca", "1-0"),
            ],
            3: [
                ("Gd Pm - Touring 1970", "Ac Montemorense", "1-0"),
                ("Cd Gambo", "Acr Seixo Mira", "0-0"),
                ("Cd Carapinheirense", "Ud Tocha", "0-0"),
                ("Gd Cova-Gala", "Gc Figueirense", "1-0"),
                ("Gd Maiorca", "Gd Os Águias", "0-1"),
            ],
            4: [
                ("Ad Ala-Arriba", "Gd Maiorca", "1-0"),
                ("Gc Figueirense", "Cd Carapinheirense", "1-0"),
                ("Ac Montemorense", "Naval 1893", "0-1"),
                ("Ud Tocha", "Cd Gambo", "1-0"),
                ("Gd Os Águias", "Gd Pm - Touring 1970", "0-1"),
            ],
            5: [
                ("Gd Cova-Gala", "Ac Montemorense", "1-0"),
                ("Gd Pm - Touring 1970", "Ad Ala-Arriba", "0-1"),
                ("Acr Seixo Mira", "Ud Tocha", "0-1"),
                ("Cd Gambo", "Gc Figueirense", "0-1"),
                ("Naval 1893", "Gd Os Águias", "1-0"),
            ],
            6: [
                ("Gd Maiorca", "Gd Pm - Touring 1970", "0-1"),
                ("Ad Ala-Arriba", "Naval 1893", "1-0"),
                ("Ac Montemorense", "Cd Carapinheirense", "1-0"),
                ("Gd Os Águias", "Gd Cova-Gala", "0-1"),
                ("Gc Figueirense", "Acr Seixo Mira", "1-0"),
            ],
            7: [
                ("Cd Gambo", "Ac Montemorense", "0-1"),
                ("Naval 1893", "Gd Maiorca", "1-0"),
                ("Cd Carapinheirense", "Gd Os Águias", "1-0"),
                ("Gd Cova-Gala", "Ad Ala-Arriba", "0-1"),
                ("Ud Tocha", "Gc Figueirense", "0-1"),
            ],
            8: [
                ("Gd Maiorca", "Gd Cova-Gala", "adiado:2026-12-05"),
                ("Ad Ala-Arriba", "Cd Carapinheirense", "adiado:2026-12-19"),
                ("Ac Montemorense", "Acr Seixo Mira", "0-1"),
                # Gd Os Águias x Cd Gambo: adiado e jogado a 25 NOV (resultado final).
                ("Gd Os Águias", "Cd Gambo", "1-0"),
                ("Gd Pm - Touring 1970", "Naval 1893", "0-1"),
            ],
            9: [
                ("Acr Seixo Mira", "Gd Os Águias", None),
                ("Cd Gambo", "Ad Ala-Arriba", "0-1"),
                ("Cd Carapinheirense", "Gd Maiorca", "1-0"),
                ("Ud Tocha", "Ac Montemorense", "1-0"),
                ("Gd Cova-Gala", "Gd Pm - Touring 1970", None),
            ],
            10: [
                ("Gd Pm - Touring 1970", "Cd Carapinheirense", None),
                ("Naval 1893", "Gd Cova-Gala", None),
                ("Gd Os Águias", "Ud Tocha", None),
                ("Gd Maiorca", "Cd Gambo", None),
                ("Ac Montemorense", "Gc Figueirense", None),
                ("Ad Ala-Arriba", "Acr Seixo Mira", None),
            ],
            11: [
                ("Ud Tocha", "Ad Ala-Arriba", None),
                ("Cd Carapinheirense", "Naval 1893", None),
                ("Gc Figueirense", "Gd Os Águias", None),
                ("Cd Gambo", "Gd Pm - Touring 1970", None),
                ("Acr Seixo Mira", "Gd Maiorca", None),
            ],
            12: [
                ("Ad Ala-Arriba", "Gc Figueirense", None),
                ("Naval 1893", "Cd Gambo", None),
                ("Gd Pm - Touring 1970", "Acr Seixo Mira", None),
                ("Gd Cova-Gala", "Cd Carapinheirense", None),
                ("Gd Maiorca", "Ud Tocha", None),
            ],
            13: [
                ("Gc Figueirense", "Gd Maiorca", None),
                ("Ud Tocha", "Gd Pm - Touring 1970", None),
                ("Cd Gambo", "Gd Cova-Gala", None),
                ("Ac Montemorense", "Gd Os Águias", None),
                ("Acr Seixo Mira", "Naval 1893", None),
            ],
        },
    },
}


def jornada_final(nome_serie: str) -> int:
    """Última jornada prevista na série (A-C: 11, D: 13)."""
    return max(SERIES[nome_serie]["jornadas"])


def construir_campeonato() -> GestorCampeonato:
    """Cria o campeonato inicial (equipas, calendário, resultados e adiamentos)."""
    g = GestorCampeonato()
    for nome_s, info in SERIES.items():
        s = Serie(nome_s)
        ids = {}
        for num, nome in enumerate(info["equipas"], start=1):
            ids[nome] = num
            s.adicionar_equipa(num, nome)

        for jornada in sorted(info["jornadas"]):
            for casa, fora, resultado in info["jornadas"][jornada]:
                jogo = s.adicionar_jogo(jornada, ids[casa], ids[fora])
                if resultado is None:
                    continue
                if resultado.startswith("adiado:"):
                    jogo.adiar(resultado.split(":", 1)[1])
                else:
                    gc, gf = resultado.split("-")
                    jogo.definir_resultado(int(gc), int(gf))
        g.series[nome_s] = s
    return g
