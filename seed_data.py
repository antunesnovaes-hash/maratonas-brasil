"""
seed_data.py - Popula o banco com dados reais/representativos para demo
"""

import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from database.models import init_db, get_session, Evento
from pipeline.normalizer import normalizar_evento, gerar_hash
from datetime import date, datetime

EVENTOS_SEED = [
    # São Paulo
    {"nome": "Maratona de São Paulo 2025", "cidade": "São Paulo", "estado": "SP",
     "data": "2025-04-06", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonadesaopaulo.com.br",
     "descricao": "A maior maratona do Brasil, percorrendo os principais pontos turísticos de SP. Largada na Av. Paulista."},
    {"nome": "Meia Maratona de São Paulo 2025", "cidade": "São Paulo", "estado": "SP",
     "data": "2025-04-06", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.maratonadesaopaulo.com.br",
     "descricao": "21km pelas ruas de São Paulo. Evento simultâneo à maratona completa. Largada na Av. Paulista."},
    {"nome": "Maratona do Rio de Janeiro 2025", "cidade": "Rio de Janeiro", "estado": "RJ",
     "data": "2025-06-22", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonariodejaneiro.com.br",
     "descricao": "Maratona internacional às margens do Aterro do Flamengo com vista para o Pão de Açúcar."},
    {"nome": "Meia Maratona do Rio 2025", "cidade": "Rio de Janeiro", "estado": "RJ",
     "data": "2025-06-22", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.maratonariodejaneiro.com.br",
     "descricao": "21km no cartão postal mais famoso do Brasil. Percurso plano e rápido pelo Aterro do Flamengo."},
    {"nome": "Maratona de Porto Alegre 2025", "cidade": "Porto Alegre", "estado": "RS",
     "data": "2025-08-17", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonaportoalegre.com.br",
     "descricao": "Maratona pelas margens do Guaíba, com largada no Parque Farroupilha. Edição comemorativa."},
    {"nome": "Maratona de Curitiba 2025", "cidade": "Curitiba", "estado": "PR",
     "data": "2025-09-14", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonadecuritiba.com.br",
     "descricao": "Percurso pelos parques e bosques de Curitiba, a cidade mais arborizada do Brasil."},
    {"nome": "Meia Maratona de Curitiba 2025", "cidade": "Curitiba", "estado": "PR",
     "data": "2025-09-14", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.maratonadecuritiba.com.br",
     "descricao": "21km pelos parques de Curitiba. Circuito verde e com muita natureza urbana."},
    {"nome": "Maratona de Florianópolis 2025", "cidade": "Florianópolis", "estado": "SC",
     "data": "2025-10-05", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonafloripa.com.br",
     "descricao": "Circuito litorâneo na Ilha da Magia com paisagens deslumbrantes do Atlântico."},
    {"nome": "Meia Maratona Internacional de Belo Horizonte 2025", "cidade": "Belo Horizonte", "estado": "MG",
     "data": "2025-07-20", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.meiabh.com.br",
     "descricao": "Clássico da capital mineira, percorrendo a Av. Afonso Pena e entorno da Praça da Liberdade."},
    {"nome": "Maratona de Brasília 2025", "cidade": "Brasília", "estado": "DF",
     "data": "2025-05-18", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonabrasilia.com.br",
     "descricao": "Maratona na capital federal, passando pelos monumentos históricos projetados por Niemeyer."},
    {"nome": "Meia Maratona de Recife 2025", "cidade": "Recife", "estado": "PE",
     "data": "2025-08-03", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.meiaderecife.com.br",
     "descricao": "Prova noturna pela orla de Boa Viagem, a mais bela praia urbana do Nordeste."},
    {"nome": "Maratona de Salvador 2025", "cidade": "Salvador", "estado": "BA",
     "data": "2025-09-28", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonasalvador.com.br",
     "descricao": "Percurso histórico pelo Centro Histórico e Pelourinho, patrimônio mundial da UNESCO."},
    {"nome": "Maratona de Fortaleza 2025", "cidade": "Fortaleza", "estado": "CE",
     "data": "2025-07-13", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonafortaleza.com.br",
     "descricao": "Largada na Praia de Iracema com percurso pela orla marítima e bairros históricos."},
    {"nome": "Meia Maratona de Manaus 2025", "cidade": "Manaus", "estado": "AM",
     "data": "2025-06-08", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.meiamanaus.com.br",
     "descricao": "Prova no coração da Amazônia, passando pelo Teatro Amazonas e orla do Negro."},
    {"nome": "Maratona Caixa de Porto Alegre 2025", "cidade": "Porto Alegre", "estado": "RS",
     "data": "2025-10-19", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratona.caixa.com.br/porto-alegre",
     "descricao": "Tradicional maratona patrocinada pela Caixa Econômica, percurso pelo centro histórico gaúcho."},
    {"nome": "Meia Maratona de Campinas 2025", "cidade": "Campinas", "estado": "SP",
     "data": "2025-05-11", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.meiadecamp.com.br",
     "descricao": "21km pelo interior paulista, largada no Parque Portugal com público animado."},
    {"nome": "Maratona de Goiânia 2025", "cidade": "Goiânia", "estado": "GO",
     "data": "2025-08-24", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonagoiania.com.br",
     "descricao": "Percurso pela Avenida Goiás e Parque Flamboyant, a cidade jardim do Centro-Oeste."},
    {"nome": "Meia Maratona de Vitória 2025", "cidade": "Vitória", "estado": "ES",
     "data": "2025-09-07", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.meiadevitoria.com.br",
     "descricao": "Prova pela ilha de Vitória com vistas para a Baía de Vitória e o continente."},
    {"nome": "Maratona de Belém 2025", "cidade": "Belém", "estado": "PA",
     "data": "2025-11-09", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonabelem.com.br",
     "descricao": "Maratona na metrópole amazônica, passando pelo Ver-o-Peso e orla do Guamá."},
    {"nome": "Meia Maratona de São Luís 2025", "cidade": "São Luís", "estado": "MA",
     "data": "2025-10-26", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.meiasaoluis.com.br",
     "descricao": "Prova pelo Centro Histórico tombado pela UNESCO, com azulejos portugueses e arquitetura colonial."},
    {"nome": "Maratona de Natal 2025", "cidade": "Natal", "estado": "RN",
     "data": "2025-06-29", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonadenatal.com.br",
     "descricao": "Largada na Praia de Ponta Negra, percurso pelas dunas e orla da cidade do Sol."},
    {"nome": "Meia Maratona de João Pessoa 2025", "cidade": "João Pessoa", "estado": "PB",
     "data": "2025-07-06", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.meiadejp.com.br",
     "descricao": "21km pelo litoral da cidade mais oriental das Américas, com praias paradisíacas."},
    {"nome": "Maratona Caixa de São Paulo 2025", "cidade": "São Paulo", "estado": "SP",
     "data": "2025-11-23", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratona.caixa.com.br/sao-paulo",
     "descricao": "Edição de fim de ano da maratona Caixa, largada no Parque Ibirapuera sob clima ameno."},
    {"nome": "Meia Maratona Asics de SP 2025", "cidade": "São Paulo", "estado": "SP",
     "data": "2025-03-30", "distancia": "21km", "tipo": "Meia Maratona",
     "link": "https://www.meiaavenidapaulista.com.br",
     "descricao": "Prova icônica pela Avenida Paulista e arredores, uma das mais disputadas do Brasil."},
    {"nome": "Maratona Internacional de Porto Alegre 2025", "cidade": "Porto Alegre", "estado": "RS",
     "data": "2025-05-25", "distancia": "42km", "tipo": "Maratona",
     "link": "https://www.maratonapoa.com.br",
     "descricao": "Maratona internacional com percurso pelo Parque Redenção e margens do Lago Guaíba."},
]


def seed():
    init_db()
    session = get_session()
    inseridos = 0
    for raw in EVENTOS_SEED:
        from datetime import date as d_type
        data_ev = None
        if raw.get("data"):
            from datetime import datetime
            try:
                data_ev = datetime.strptime(raw["data"], "%Y-%m-%d").date()
            except:
                pass
        dist_map = {"42km": 42.195, "21km": 21.0975}
        hash_val = gerar_hash(raw["nome"], raw["cidade"], raw["estado"], data_ev,
                               dist_map.get(raw.get("distancia", ""), 42.195))
        if session.query(Evento).filter_by(hash_dedup=hash_val).first():
            continue
        ev = Evento(
            nome=raw["nome"],
            nome_norm=raw["nome"].lower(),
            cidade=raw["cidade"],
            estado=raw["estado"],
            data_evento=data_ev,
            distancia_km=dist_map.get(raw.get("distancia",""), 42.195),
            tipo=raw.get("tipo","Maratona"),
            descricao=raw.get("descricao",""),
            link=raw.get("link",""),
            fonte="seed_data",
            hash_dedup=hash_val,
        )
        session.add(ev)
        inseridos += 1
    session.commit()
    session.close()
    print(f"[SEED] {inseridos} eventos inseridos.")

if __name__ == "__main__":
    seed()
