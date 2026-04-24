from dotenv import load_dotenv
import os

load_dotenv()


TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

FILTROS = {
    "cargos": ["Estagio TI", "Desenvolvedor Junior", "Desenvolvedor Junior Javascript", "Software Engineer"],
    "cidades": ["São Paulo", "Remote", "Hibrido", "Remoto"],
    "salario_minimo": 5000,  # 0 para ignorar filtro de salário
}

SCRAPERS_ATIVOS = {
    "linkedin": True,
    "indeed": True,
    "gupy": True,
}

DELAY_ENTRE_REQUESTS = (2, 5) 

HORARIOS_EXECUCAO = ["08:00", "12:00", "18:00"]

ARQUIVO_VAGAS_SALVAS = "data/vagas_enviadas.json"
ARQUIVO_LOGS = "data/scraper_logs.json"