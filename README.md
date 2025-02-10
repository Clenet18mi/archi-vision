# Archi-Vision

Outil d'analyse de données avec traitement de fichiers et génération automatique de graphiques.

## 🚀 Features

- ✅ Traitement de fichiers CSV/JSON avec validation
- ✅ Génération de graphiques automatiques (matplotlib, plotly)
- ✅ API ultra-rapide avec FastAPI et async
- ✅ Intégration Docker complète
- ✅ Base de données PostgreSQL avec Alembic migrations
- ✅ Interface web moderne avec Chart.js
- ✅ Export des résultats en PDF/Excel
- ✅ Cache Redis pour performances

## 📋 Prérequis

- Python 3.10+
- PostgreSQL 14+
- Docker (optionnel)
- Redis (optionnel, pour le cache)

## 🔧 Installation

```bash
pip install -r requirements.txt
alembic upgrade head
```

## 🏃 Démarrage

```bash
uvicorn main:app --reload
```

API disponible sur `http://localhost:8000`
Documentation : `http://localhost:8000/docs`

## 📦 Technologies

- FastAPI
- Python 3.10+
- Pandas
- Matplotlib / Plotly
- PostgreSQL
- Alembic (migrations)
- Docker
- Redis
