# 📰 Monitor de Notícias com IA

Sistema automatizado para coletar, processar e notificar notícias em tempo real usando web scraping e inteligência artificial.

---

## 🚀 Começando

### Pré-requisitos

- Python 3.12+
- Redis
- Git

### Instalação

```bash
# Clone o projeto
git clone https://github.com/Mzambon00/monitor-de-noticias-ia.git
cd monitor-de-noticias-ia

# Crie o ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate      # Windows

# Instale as dependências
pip install -r requirements.txt

# Configure o ambiente
cp .env.example .env
# Edite o .env com suas configurações

# Execute as migrações
python manage.py migrate
python manage.py createsuperuser
