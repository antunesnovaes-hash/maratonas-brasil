#!/usr/bin/env python3
"""
main.py - Ponto de entrada principal do sistema Maratonas Brasil
"""

import sys
import os
import argparse
from loguru import logger

# Configura logger
logger.remove()
logger.add(sys.stderr, format="<green>{time:HH:mm:ss}</green> | <level>{level}</level> | {message}")
logger.add("logs/maratonas_{time:YYYY-MM-DD}.log", rotation="1 day", retention="30 days")

os.makedirs("logs", exist_ok=True)
os.makedirs("data", exist_ok=True)


def cmd_seed(args):
    """Popula banco com dados de exemplo."""
    from seed_data import seed
    seed()


def cmd_coletar(args):
    """Executa coleta completa de todos os scrapers."""
    from pipeline.orchestrator import executar_coleta_completa
    resultado = executar_coleta_completa()
    print(f"\n✅ Resultado: {resultado}")


def cmd_email(args):
    """Envia e-mail de alerta imediatamente."""
    from dotenv import load_dotenv
    load_dotenv()
    from notifications.email_notifier import carregar_eventos_para_email, enviar_alerta_diario
    todos, novos = carregar_eventos_para_email()
    ok = enviar_alerta_diario(todos, novos)
    if ok:
        print("✅ E-mail enviado com sucesso!")
    else:
        print("❌ Falha ao enviar e-mail. Verifique as configurações no .env")


def cmd_dashboard(args):
    """Inicia o dashboard Streamlit."""
    import subprocess
    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        "dashboard/app.py",
        "--server.port", "8501",
        "--server.address", "0.0.0.0",
        "--theme.base", "dark",
        "--theme.primaryColor", "#e63946",
        "--theme.backgroundColor", "#0d0d0d",
        "--theme.secondaryBackgroundColor", "#1a1a2e",
    ])


def cmd_scheduler(args):
    """Inicia o agendador automático."""
    from dotenv import load_dotenv
    load_dotenv()
    from scheduler.scheduler import iniciar_scheduler
    iniciar_scheduler()


def cmd_init(args):
    """Inicializa o banco de dados."""
    from database.models import init_db
    init_db()
    print("✅ Banco de dados inicializado.")


def cmd_status(args):
    """Exibe status do sistema."""
    from database.models import get_session, Evento, LogColeta
    from datetime import date, timedelta
    session = get_session()
    total   = session.query(Evento).count()
    futuros = session.query(Evento).filter(Evento.data_evento >= date.today()).count()
    prox30  = session.query(Evento).filter(
        Evento.data_evento >= date.today(),
        Evento.data_evento <= date.today() + timedelta(days=30)
    ).count()
    ultima  = session.query(LogColeta).order_by(LogColeta.inicio.desc()).first()
    session.close()
    print(f"""
╔══════════════════════════════════════════════╗
║        🏃 MARATONAS BRASIL — STATUS          ║
╠══════════════════════════════════════════════╣
║  Total de eventos no banco : {total:>5}          ║
║  Eventos futuros           : {futuros:>5}          ║
║  Próximos 30 dias          : {prox30:>5}          ║
║  Última coleta             : {"N/A" if not ultima else str(ultima.inicio)[:16]:>16} ║
╚══════════════════════════════════════════════╝
""")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="🏃 Maratonas Brasil — Sistema de coleta e monitoramento",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos:
  python main.py init           # Inicializa banco de dados
  python main.py seed           # Insere dados de exemplo
  python main.py coletar        # Executa coleta agora
  python main.py dashboard      # Abre o dashboard web
  python main.py email          # Envia alerta por e-mail
  python main.py scheduler      # Inicia agendamento automático (diário)
  python main.py status         # Exibe estatísticas do banco
        """
    )
    subparsers = parser.add_subparsers(dest="comando", required=True)
    subparsers.add_parser("init",      help="Inicializa o banco de dados")
    subparsers.add_parser("seed",      help="Insere dados de exemplo")
    subparsers.add_parser("coletar",   help="Executa coleta de todos os scrapers")
    subparsers.add_parser("dashboard", help="Inicia o Dashboard Streamlit")
    subparsers.add_parser("email",     help="Envia alerta diário por e-mail agora")
    subparsers.add_parser("scheduler", help="Inicia o agendador automático")
    subparsers.add_parser("status",    help="Exibe status e estatísticas")

    args = parser.parse_args()

    cmds = {
        "init": cmd_init, "seed": cmd_seed, "coletar": cmd_coletar,
        "dashboard": cmd_dashboard, "email": cmd_email,
        "scheduler": cmd_scheduler, "status": cmd_status,
    }
    cmds[args.comando](args)
