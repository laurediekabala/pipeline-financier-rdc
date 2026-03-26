.PHONY: help build up down logs restart clean

help:
	@echo "🚀 Pipeline Finance - Commandes Disponibles"
	@echo ""
	@echo "make build       - Construire les images Docker"
	@echo "make up          - Démarrer les conteneurs"
	@echo "make down        - Arrêter les conteneurs"
	@echo "make restart     - Redémarrer les conteneurs"
	@echo "make logs        - Voir les logs en temps réel"
	@echo "make clean       - Arrêter et supprimer tout"
	@echo "make shell       - Accéder au shell du pipeline"
	@echo ""

build:
	@echo "🔨 Construction des images Docker..."
	docker-compose build

up:
	@echo "🚀 Démarrage des conteneurs..."
	docker-compose up -d
	@echo "✅ Conteneurs démarrés!"
	@echo "📊 Dashboard Prefect: http://localhost:4200"

down:
	@echo "⛔ Arrêt des conteneurs..."
	docker-compose down

restart:
	@echo "🔄 Redémarrage des conteneurs..."
	docker-compose restart
	@echo "✅ Redémarrés!"

logs:
	@echo "📋 Logs en temps réel (Ctrl+C pour arrêter)..."
	docker-compose logs -f

clean:
	@echo "🗑️  Nettoyage complet..."
	docker-compose down -v
	@echo "✅ Nettoyé!"

shell:
	@echo "🐚 Accès au shell du pipeline..."
	docker-compose exec pipeline bash

status:
	@echo "📊 État des conteneurs:"
	docker-compose ps

env:
	@echo "📋 Vérification de la configuration..."
	@if [ -f .env ]; then \
		echo "✅ Fichier .env trouvé"; \
	else \
		echo "❌ Fichier .env manquant"; \
		echo "   Exécuter: cp .env.docker .env"; \
	fi
