# 📰 Monitor de Notícias com IA

Sistema automatizado para coletar, processar e notificar notícias em tempo real usando web scraping e inteligência artificial.

## 🚀 Começando

### Pré-requisitos
- Python 3.12+
- Redis
- Git

### Instalação

```bash
git clone https://github.com/Mzambon00/monitor-de-noticias-ia.git
cd monitor-de-noticias-ia
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate      # Windows
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
Executando
bash
# Terminal 1
python manage.py runserver

# Terminal 2
celery -A core worker --loglevel=info

# Terminal 3
redis-server
Acesse: http://localhost:8000/admin

💡 Como Funciona
Cadastre fontes de notícias (sites ou RSS)

Cadastre palavras-chave para monitorar

O sistema coleta notícias automaticamente a cada hora

Notificações são enviadas quando encontra algo relevante

🔧 Comandos Úteis
bash
python manage.py createsuperuser
python manage.py shell
>>> from scraper.tasks import scrape_all_sources
>>> scrape_all_sources.delay()
>>> from news.models import NewsArticle
>>> NewsArticle.objects.all().count()
📡 API Endpoints
Endpoint	Descrição
GET /api/news/	Lista todas as notícias
GET /api/news/?keyword=tecnologia	Filtra por palavra
GET /api/keywords/	Lista palavras-chave
GET /api/sources/	Lista fontes
POST /api/sources/scrape_now/	Força coleta
📁 Estrutura
text
news_scraper/
├── core/           # Configurações
├── news/           # Modelos e admin
├── scraper/        # Coleta de notícias
├── notifications/  # Alertas
├── api/            # Endpoints REST
├── static/         # Arquivos estáticos
└── templates/      # Páginas HTML
🐛 Problemas Comuns
bash
pip install celery           # Erro: No module 'celery'
pip install djangorestframework  # Erro: No module 'rest_framework'
docker run -d -p 6379:6379 redis  # Redis não conecta
📦 Dependências
Django 6.0

Celery 5.6

BeautifulSoup4 4.14

Feedparser 6.0

Django REST 3.17

📝 Licença
MIT

👨‍💻 Autor
Mzambon00

GitHub: @Mzambon00

Projeto: monitor-de-noticias-ia

⭐ Deixe uma estrela no repositório!

