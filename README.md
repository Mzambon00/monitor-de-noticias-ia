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
