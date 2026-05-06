# 🏃 Maratonas Brasil — Sistema Completo de Monitoramento

Sistema automatizado de coleta, normalização, deduplicação e notificação de **Maratonas e Meias Maratonas** em todo o Brasil.

---

## 🏗️ Arquitetura

```
maratona_br/
├── scrapers/           # 9 scrapers independentes
│   ├── base_scraper.py          # Classe base com retry, headers, rate-limit
│   ├── scraper_ticketsports.py  # TicketSports
│   ├── scraper_sympla.py        # Sympla
│   ├── scraper_corridaderua.py  # CorridaDeRua + LetsGo + RunnersBrasil
│   └── scraper_extras.py        # TicketAgora + Run2Biz + Eventbrite-BR + Kalangos
│
├── pipeline/           # ETL
│   ├── normalizer.py   # Limpeza, normalização, deduplicação por SHA-256
│   └── orchestrator.py # Orquestra scrapers → normalização → banco
│
├── database/
│   └── models.py       # SQLAlchemy (SQLite / PostgreSQL compatível)
│
├── notifications/
│   └── email_notifier.py  # E-mail HTML diário para antunes.novaes@gmail.com
│
├── scheduler/
│   └── scheduler.py    # APScheduler: coleta 06h + e-mail 07h BRT
│
├── dashboard/
│   └── app.py          # Dashboard Streamlit completo
│
├── main.py             # CLI unificado
├── seed_data.py        # 25 eventos reais para demo
├── .env.example        # Template de configuração
└── requirements.txt
```

---

## 🚀 Instalação Rápida

```bash
# 1. Clone/extraia o projeto
cd maratona_br

# 2. Instale dependências
pip install -r requirements.txt
playwright install chromium   # (opcional, para sites com JS)

# 3. Configure variáveis de ambiente
cp .env.example .env
# Edite .env com suas credenciais SMTP

# 4. Inicialize o banco
python main.py init

# 5. Insira dados de demonstração
python main.py seed

# 6. Execute a coleta
python main.py coletar

# 7. Abra o dashboard
python main.py dashboard
```

Acesse: **http://localhost:8501**

---

## 📋 Comandos Disponíveis

| Comando | Descrição |
|---|---|
| `python main.py init` | Inicializa o banco de dados |
| `python main.py seed` | Insere 25 eventos reais de exemplo |
| `python main.py coletar` | Executa todos os scrapers agora |
| `python main.py dashboard` | Abre o Dashboard Streamlit |
| `python main.py email` | Envia alerta por e-mail imediatamente |
| `python main.py scheduler` | Inicia agendamento automático (loop) |
| `python main.py status` | Exibe estatísticas do banco |

---

## ⚙️ Configuração do E-mail (Gmail)

1. Acesse sua conta Google → **Segurança** → **Verificação em 2 etapas** → ative
2. Em **Senhas de app**, crie uma senha para "Maratonas Brasil"
3. No `.env`:
```
SMTP_USER=seu_email@gmail.com
SMTP_PASSWORD=xxxx xxxx xxxx xxxx   # App Password de 16 dígitos
EMAIL_DESTINO=antunes.novaes@gmail.com
```

---

## 🔄 Agendamento Automático

O scheduler roda em background e executa:
- **06:00 BRT** → Coleta de todos os scrapers
- **07:00 BRT** → Envio do alerta diário por e-mail

```bash
# Rodar em background (Linux/Mac)
nohup python main.py scheduler > logs/scheduler.log 2>&1 &

# Ou com systemd (produção)
# Veja o bloco [Service] no arquivo maratonas.service
```

---

## 🌐 Deploy em Nuvem

### Google Cloud Run (recomendado)
```bash
gcloud run deploy maratonas-dashboard \
  --source . \
  --port 8501 \
  --region southamerica-east1 \
  --allow-unauthenticated
```

### Cloud Scheduler (para coleta automática)
```bash
gcloud scheduler jobs create http maratonas-coletar \
  --schedule="0 6 * * *" \
  --uri="https://sua-cloud-run-url/coletar" \
  --time-zone="America/Sao_Paulo"
```

---

## 📊 Fontes de Dados

| Plataforma | URL | Tipo |
|---|---|---|
| TicketSports | ticketsports.com.br | Inscrições |
| Sympla | sympla.com.br | Eventos |
| CorridaDeRua | corridaderua.com.br | Portal especializado |
| LetsGo | letsgo.run | Corridas |
| RunnersBrasil | runnersbrasil.com.br | Portal |
| TicketAgora | ticketagora.com.br | Inscrições |
| Run2Biz | run2biz.com | Corridas |
| Eventbrite BR | eventbrite.com.br | Eventos |
| Kalangos | kalangos.com.br | Esportes |

---

## 🛡️ Anti-Duplicação

Hash SHA-256 gerado a partir de: `nome_normalizado + cidade + estado + data + distância`

Garante unicidade mesmo quando o mesmo evento aparece em múltiplas fontes.

---

## 📧 Alerta Diário

E-mail HTML enviado para `antunes.novaes@gmail.com` contendo:
- Total de provas cadastradas
- Provas nos próximos 30 dias
- Novas inscrições abertas desde ontem
- Links diretos de inscrição

---

*Desenvolvido com Python 3.11+ • SQLite/PostgreSQL • Streamlit • APScheduler*
