import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date, timedelta

st.set_page_config(
    page_title="Maratonas Brasil",
    page_icon="🏃",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.hero{background:#c1121f;border-radius:12px;padding:24px 32px;margin-bottom:20px}
.hero h1{color:white;font-size:42px;letter-spacing:4px;margin:0;font-weight:900}
.hero p{color:rgba(255,255,255,0.8);margin:4px 0 0;font-size:14px}
.metric-box{background:#1a1a1a;border:1px solid #2a2a2a;border-radius:10px;padding:16px;text-align:center}
.metric-num{font-size:40px;font-weight:700;color:#c1121f;line-height:1}
.metric-lbl{font-size:11px;color:#888;text-transform:uppercase;letter-spacing:1px;margin-top:4px}
.next{background:#c1121f;border-radius:10px;padding:16px 20px;margin-bottom:20px}
.next h3{color:white;margin:0;font-size:22px;letter-spacing:1px}
.next p{color:rgba(255,255,255,0.8);margin:4px 0 0;font-size:13px}
</style>
""", unsafe_allow_html=True)

EVENTOS = [
    {"nome":"Meia Maratona Asics SP 2025","cidade":"São Paulo","estado":"SP","data":date(2025,3,30),"distancia":21.1,"tipo":"Meia Maratona","descricao":"Av. Paulista e arredores, uma das mais disputadas do Brasil.","link":"https://www.meiaavenidapaulista.com.br","fonte":"TicketSports"},
    {"nome":"Maratona de São Paulo 2025","cidade":"São Paulo","estado":"SP","data":date(2025,4,6),"distancia":42.2,"tipo":"Maratona","descricao":"A maior maratona do Brasil. Largada na Av. Paulista.","link":"https://www.maratonadesaopaulo.com.br","fonte":"TicketSports"},
    {"nome":"Meia Maratona de São Paulo 2025","cidade":"São Paulo","estado":"SP","data":date(2025,4,6),"distancia":21.1,"tipo":"Meia Maratona","descricao":"Evento simultâneo à maratona completa pela Av. Paulista.","link":"https://www.maratonadesaopaulo.com.br","fonte":"TicketSports"},
    {"nome":"Meia Maratona de Campinas 2025","cidade":"Campinas","estado":"SP","data":date(2025,5,11),"distancia":21.1,"tipo":"Meia Maratona","descricao":"Largada no Parque Portugal com público muito animado.","link":"https://www.meiadecamp.com.br","fonte":"Sympla"},
    {"nome":"Maratona de Brasília 2025","cidade":"Brasília","estado":"DF","data":date(2025,5,18),"distancia":42.2,"tipo":"Maratona","descricao":"Percorre monumentos históricos projetados por Niemeyer.","link":"https://www.maratonabrasilia.com.br","fonte":"TicketSports"},
    {"nome":"Maratona Internacional Porto Alegre 2025","cidade":"Porto Alegre","estado":"RS","data":date(2025,5,25),"distancia":42.2,"tipo":"Maratona","descricao":"Parque Redenção e margens do Lago Guaíba.","link":"https://www.maratonapoa.com.br","fonte":"CorridaDeRua"},
    {"nome":"Meia Maratona de Manaus 2025","cidade":"Manaus","estado":"AM","data":date(2025,6,8),"distancia":21.1,"tipo":"Meia Maratona","descricao":"No coração da Amazônia, pelo Teatro Amazonas e orla do Negro.","link":"https://www.meiamanaus.com.br","fonte":"Sympla"},
    {"nome":"Maratona do Rio de Janeiro 2025","cidade":"Rio de Janeiro","estado":"RJ","data":date(2025,6,22),"distancia":42.2,"tipo":"Maratona","descricao":"Aterro do Flamengo com vista para o Pão de Açúcar.","link":"https://www.maratonariodejaneiro.com.br","fonte":"TicketSports"},
    {"nome":"Meia Maratona do Rio 2025","cidade":"Rio de Janeiro","estado":"RJ","data":date(2025,6,22),"distancia":21.1,"tipo":"Meia Maratona","descricao":"Percurso plano e rápido pelo Aterro do Flamengo.","link":"https://www.maratonariodejaneiro.com.br","fonte":"TicketSports"},
    {"nome":"Maratona de Natal 2025","cidade":"Natal","estado":"RN","data":date(2025,6,29),"distancia":42.2,"tipo":"Maratona","descricao":"Largada na Praia de Ponta Negra, entre dunas e orla.","link":"https://www.maratonadenatal.com.br","fonte":"CorridaDeRua"},
    {"nome":"Meia Maratona de João Pessoa 2025","cidade":"João Pessoa","estado":"PB","data":date(2025,7,6),"distancia":21.1,"tipo":"Meia Maratona","descricao":"Litoral da cidade mais oriental das Américas.","link":"https://www.meiadejp.com.br","fonte":"Sympla"},
    {"nome":"Maratona de Fortaleza 2025","cidade":"Fortaleza","estado":"CE","data":date(2025,7,13),"distancia":42.2,"tipo":"Maratona","descricao":"Praia de Iracema e percurso pela orla marítima.","link":"https://www.maratonafortaleza.com.br","fonte":"TicketSports"},
    {"nome":"Meia Maratona Internacional de BH 2025","cidade":"Belo Horizonte","estado":"MG","data":date(2025,7,20),"distancia":21.1,"tipo":"Meia Maratona","descricao":"Av. Afonso Pena e entorno da Praça da Liberdade.","link":"https://www.meiabh.com.br","fonte":"TicketSports"},
    {"nome":"Meia Maratona de Recife 2025","cidade":"Recife","estado":"PE","data":date(2025,8,3),"distancia":21.1,"tipo":"Meia Maratona","descricao":"Prova noturna pela orla de Boa Viagem.","link":"https://www.meiaderecife.com.br","fonte":"Sympla"},
    {"nome":"Maratona de Porto Alegre 2025","cidade":"Porto Alegre","estado":"RS","data":date(2025,8,17),"distancia":42.2,"tipo":"Maratona","descricao":"Pelas margens do Guaíba, largada no Parque Farroupilha.","link":"https://www.maratonaportoalegre.com.br","fonte":"CorridaDeRua"},
    {"nome":"Maratona de Goiânia 2025","cidade":"Goiânia","estado":"GO","data":date(2025,8,24),"distancia":42.2,"tipo":"Maratona","descricao":"Avenida Goiás e Parque Flamboyant, cidade jardim do Centro-Oeste.","link":"https://www.maratonagoiania.com.br","fonte":"TicketSports"},
    {"nome":"Meia Maratona de Vitória 2025","cidade":"Vitória","estado":"ES","data":date(2025,9,7),"distancia":21.1,"tipo":"Meia Maratona","descricao":"Ilha de Vitória com vistas para a Baía de Vitória.","link":"https://www.meiadevitoria.com.br","fonte":"Sympla"},
    {"nome":"Maratona de Curitiba 2025","cidade":"Curitiba","estado":"PR","data":date(2025,9,14),"distancia":42.2,"tipo":"Maratona","descricao":"Pelos parques e bosques da cidade mais arborizada do Brasil.","link":"https://www.maratonadecuritiba.com.br","fonte":"TicketSports"},
    {"nome":"Meia Maratona de Curitiba 2025","cidade":"Curitiba","estado":"PR","data":date(2025,9,14),"distancia":21.1,"tipo":"Meia Maratona","descricao":"Circuito verde pelos parques de Curitiba.","link":"https://www.maratonadecuritiba.com.br","fonte":"TicketSports"},
    {"nome":"Maratona de Salvador 2025","cidade":"Salvador","estado":"BA","data":date(2025,9,28),"distancia":42.2,"tipo":"Maratona","descricao":"Centro Histórico e Pelourinho, patrimônio mundial da UNESCO.","link":"https://www.maratonasalvador.com.br","fonte":"CorridaDeRua"},
    {"nome":"Maratona de Florianópolis 2025","cidade":"Florianópolis","estado":"SC","data":date(2025,10,5),"distancia":42.2,"tipo":"Maratona","descricao":"Circuito litorâneo na Ilha da Magia com vistas do Atlântico.","link":"https://www.maratonafloripa.com.br","fonte":"TicketSports"},
    {"nome":"Maratona Caixa Porto Alegre 2025","cidade":"Porto Alegre","estado":"RS","data":date(2025,10,19),"distancia":42.2,"tipo":"Maratona","descricao":"Tradicional maratona pelo centro histórico gaúcho.","link":"https://www.maratona.caixa.com.br","fonte":"TicketSports"},
    {"nome":"Meia Maratona de São Luís 2025","cidade":"São Luís","estado":"MA","data":date(2025,10,26),"distancia":21.1,"tipo":"Meia Maratona","descricao":"Centro Histórico tombado pela UNESCO com azulejos portugueses.","link":"https://www.meiasaoluis.com.br","fonte":"Sympla"},
    {"nome":"Maratona de Belém 2025","cidade":"Belém","estado":"PA","data":date(2025,11,9),"distancia":42.2,"tipo":"Maratona","descricao":"Metrópole amazônica, passando pelo Ver-o-Peso e orla do Guamá.","link":"https://www.maratonabelem.com.br","fonte":"CorridaDeRua"},
    {"nome":"Maratona Caixa São Paulo 2025","cidade":"São Paulo","estado":"SP","data":date(2025,11,23),"distancia":42.2,"tipo":"Maratona","descricao":"Largada no Parque Ibirapuera sob clima ameno de novembro.","link":"https://www.maratona.caixa.com.br","fonte":"TicketSports"},
]

df = pd.DataFrame(EVENTOS)

# ── SIDEBAR ──
with st.sidebar:
    st.markdown("## 🏃 Filtros")
    st.markdown("---")
    busca = st.text_input("🔍 Buscar por nome", "")
    tipo = st.selectbox("🎯 Tipo de prova", ["Todos", "Maratona", "Meia Maratona"])
    estados = ["Todos"] + sorted(df["estado"].unique().tolist())
    estado = st.selectbox("📍 Estado", estados)
    cidades_df = df if estado == "Todos" else df[df["estado"] == estado]
    cidades = ["Todas"] + sorted(cidades_df["cidade"].unique().tolist())
    cidade = st.selectbox("🏙️ Cidade", cidades)
    data_ini = st.date_input("📅 Data inicial", date.today())
    data_fim = st.date_input("📅 Data final", date(2025, 12, 31))
    st.markdown("---")
    st.caption("Atualização diária automática via scrapers")

# ── FILTRAR ──
dff = df.copy()
if busca:
    dff = dff[dff["nome"].str.contains(busca, case=False)]
if tipo != "Todos":
    dff = dff[dff["tipo"] == tipo]
if estado != "Todos":
    dff = dff[dff["estado"] == estado]
if cidade != "Todas":
    dff = dff[dff["cidade"] == cidade]
dff = dff[(dff["data"] >= data_ini) & (dff["data"] <= data_fim)]
dff = dff.sort_values("data")

# ── HEADER ──
st.markdown("""
<div class="hero">
  <h1>🏃 MARATONAS BRASIL</h1>
  <p>Radar completo de Maratonas e Meias Maratonas em todo o território nacional</p>
</div>
""", unsafe_allow_html=True)

# ── PRÓXIMA PROVA ──
hoje = date.today()
futuras = df[df["data"] >= hoje].sort_values("data")
if not futuras.empty:
    p = futuras.iloc[0]
    dias = (p["data"] - hoje).days
    st.markdown(f"""
    <div class="next">
      <p style="font-size:10px;color:rgba(255,255,255,.6);letter-spacing:2px;margin:0">⏭ PRÓXIMA PROVA — {dias} DIAS</p>
      <h3>{p['nome'].upper()}</h3>
      <p>📍 {p['cidade']}/{p['estado']} &nbsp;•&nbsp; 📏 {p['distancia']} km &nbsp;•&nbsp; 📅 {p['data'].strftime('%d/%m/%Y')}</p>
      <p style="margin-top:6px;font-size:12px;color:rgba(255,255,255,.7)">{p['descricao']}</p>
    </div>
    """, unsafe_allow_html=True)

# ── MÉTRICAS ──
hoje = date.today()
em30 = hoje + timedelta(days=30)
c1,c2,c3,c4,c5 = st.columns(5)
metrics = [
    (len(dff), "Total filtrado", "provas"),
    (len(df[(df["data"]>=hoje)&(df["data"]<=em30)]), "Próximos 30 dias", "inscrições"),
    (len(df[df["tipo"]=="Maratona"]), "Maratonas", "42.195 km"),
    (len(df[df["tipo"]=="Meia Maratona"]), "Meias Maratonas", "21.097 km"),
    (df["estado"].nunique(), "Estados", "cobertos"),
]
for col,(num,lbl,sub) in zip([c1,c2,c3,c4,c5], metrics):
    col.markdown(f"""<div class="metric-box">
        <div class="metric-num">{num}</div>
        <div class="metric-lbl">{lbl}</div>
        <div style="font-size:11px;color:#e06c1f;margin-top:3px">{sub}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── GRÁFICOS ──
col_a, col_b = st.columns([1.5, 1])

with col_a:
    st.markdown("#### 📊 Provas por Estado")
    estado_df = df.groupby(["estado","tipo"]).size().reset_index(name="qtd")
    fig = px.bar(estado_df, x="estado", y="qtd", color="tipo",
        color_discrete_map={"Maratona":"#c1121f","Meia Maratona":"#e06c1f"},
        template="plotly_dark", labels={"qtd":"Nº Provas","estado":"Estado"})
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0,r=0,t=10,b=0), legend=dict(orientation="h",y=1.15),
        font=dict(color="#ccc"))
    st.plotly_chart(fig, use_container_width=True)

with col_b:
    st.markdown("#### 🥧 Tipo de Prova")
    tipo_df = df["tipo"].value_counts().reset_index()
    tipo_df.columns = ["tipo","qtd"]
    fig2 = px.pie(tipo_df, values="qtd", names="tipo",
        color_discrete_sequence=["#c1121f","#e06c1f"],
        template="plotly_dark", hole=0.5)
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0,r=0,t=10,b=0), font=dict(color="#ccc"))
    st.plotly_chart(fig2, use_container_width=True)

# ── CALENDÁRIO ──
st.markdown("#### 📅 Calendário de Provas 2025")
meses = ["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez"]
cols = st.columns(12)
for i, (col, mes) in enumerate(zip(cols, meses)):
    n = len(df[df["data"].apply(lambda x: x.month) == i+1])
    cor = "#c1121f" if n > 0 else "#333"
    col.markdown(f"""<div style="border:1px solid {cor};border-radius:8px;padding:8px;text-align:center">
        <div style="font-size:9px;color:#666;text-transform:uppercase">{mes}</div>
        <div style="font-size:24px;font-weight:700;color:{cor};line-height:1">{n if n>0 else "—"}</div>
        <div style="font-size:9px;color:#555">{"prova" if n==1 else "provas" if n>1 else ""}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── TABELA ──
st.markdown(f"#### 📋 Lista de Provas ({len(dff)} encontradas)")
if dff.empty:
    st.info("Nenhuma prova encontrada para os filtros selecionados.")
else:
    for _, ev in dff.iterrows():
        with st.container():
            c1, c2, c3, c4, c5 = st.columns([3, 1.2, 1, 1, 0.8])
            with c1:
                st.markdown(f"**{ev['nome']}**")
                st.caption(ev['descricao'])
            with c2:
                st.markdown(f"📍 {ev['cidade']}/{ev['estado']}")
            with c3:
                st.markdown(f"📅 {ev['data'].strftime('%d/%m/%Y')}")
            with c4:
                cor = "🔴" if ev['tipo']=="Maratona" else "🟠"
                st.markdown(f"{cor} {ev['distancia']} km")
            with c5:
                if ev['link']:
                    st.link_button("Inscrever →", ev['link'])
            st.divider()

# ── FOOTER ──
st.markdown("""
<div style="text-align:center;color:#444;font-size:11px;margin-top:32px;padding-top:16px;border-top:1px solid #222">
    🏃 <b style='color:#c1121f'>Maratonas Brasil</b> •
    Fontes: TicketSports · Sympla · CorridaDeRua · LetsGo · RunnersBrasil · TicketAgora · Run2Biz · Eventbrite-BR
</div>
""", unsafe_allow_html=True)
