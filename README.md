# Archi-Vision

Outil d'analyse de données avec traitement de fichiers et génération automatique de graphiques.

## 🚀 Démarrage Rapide (Docker)

```bash
# Démarrer tous les services
docker-compose up -d

# Les migrations Alembic s'exécutent automatiquement au démarrage
# Si besoin, exécuter manuellement :
docker-compose exec archi-vision alembic upgrade head

# Accéder à l'API
# http://localhost:8001
# Documentation: http://localhost:8001/docs
```

## 📋 Prérequis

- Docker & Docker Compose

## 🔧 Commandes Utiles

```bash
# Voir les logs
docker-compose logs -f archi-vision

# Arrêter les services
docker-compose down

# Redémarrer
docker-compose restart

# Exécuter les migrations
docker-compose exec archi-vision alembic upgrade head
```

## 📦 Technologies

- FastAPI
- Python 3.11
- PostgreSQL 14
- Redis
- Pandas
- Matplotlib / Plotly
- Alembic (migrations)

## 🌐 Ports

- API : http://localhost:8001
- Documentation : http://localhost:8001/docs
- PostgreSQL : localhost:5432
- Redis : localhost:6379

## 📝 Endpoints

- `POST /upload/csv` - Upload fichier CSV
- `POST /upload/json` - Upload fichier JSON
- `POST /generate-chart` - Générer un graphique
- `GET /charts/{chart_id}` - Récupérer un graphique
- `GET /health` - Health check
