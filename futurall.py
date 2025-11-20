import heapq

# candidatos 
candidatos = {
    "C1": {"nome": "Amanda", "skills": {"python", "sql"}, "xp": 1},
    "C2": {"nome": "Pietro", "skills": {"java", "backend"}, "xp": 2},
    "C3": {"nome": "Bruno", "skills": {"suporte", "redes"}, "xp": 1},
    "C4": {"nome": "Clara", "skills": {"python", "ml", "cloud"}, "xp": 3},
    "C5": {"nome": "Lucas", "skills": {"html", "css", "analise"}, "xp": 1},
    "C6": {"nome": "Marina", "skills": {"java", "sql"}, "xp": 2},
    "C7": {"nome": "Rafael", "skills": {"javascript", "html", "python"}, "xp": 2},
    "C8": {"nome": "Julia", "skills": {"backend", "devops", "css"}, "xp": 1},
}

# vagas 
vagas = {
    "V1": {"skills": {"python", "sql"}, "peso": 1, "titulo": "Dados Júnior"},
    "V2": {"skills": {"java", "backend"}, "peso": 1, "titulo": "Backend Júnior"},
    "V3": {"skills": {"cloud", "ml"}, "peso": 2, "titulo": "Analista Cloud"},
    "V4": {"skills": {"html", "css", "javascript"}, "peso": 1, "titulo": "Front-end Júnior"},
}


def compatibilidade(c, v):
    sc = candidatos[c]["skills"]
    sv = vagas[v]["skills"]
    comum = sc & sv
    xp = candidatos[c]["xp"] * vagas[v]["peso"]
    return len(comum) + xp


def montar_grafo():
    g = {}
    for c in candidatos:
        g[c] = []
        for v in vagas:
            s = compatibilidade(c, v)
            if s > 0:
                g[c].append([v, s])
    return g


def processar_selecao():
    g = montar_grafo()
    heap = []

    for c in g:
        for v, s in g[c]:
            heapq.heappush(heap, (-s, c, v))

    usados_c = set()
    usados_v = set()
    selecionados = []

    while heap:
        s, c, v = heapq.heappop(heap)
        s = -s
        if c not in usados_c and v not in usados_v:
            usados_c.add(c)
            usados_v.add(v)
            selecionados.append((c, v, s))

    return selecionados


def mostrar_selecao():
    print("\nResultado da seleção de candidatos\n")
    r = processar_selecao()

    for c, v, s in r:
        nome = candidatos[c]["nome"]
        titulo = vagas[v]["titulo"]
        print(f"{c} ({nome}) -> {titulo}  (score {s})")

if __name__ == "__main__":
    mostrar_selecao()
