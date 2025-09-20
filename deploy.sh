#!/bin/bash
# Script de déploiement
export API_TOKEN="at_1234567890abcdefghijklmnop"
export DB_PASSWORD="deployment_secret_pwd"

echo "Déploiement en cours..."
curl -H "Authorization: Bearer $API_TOKEN" https://api.example.com/deploy
