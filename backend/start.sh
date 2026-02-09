#!/bin/bash

mkdir -p /backend/logs

(
  while true; do
    echo "$(date) - Actualizando network.json..."
    python /backend/database/updateinfowiki.py >> /backend/logs/updateinfowiki.log 2>&1
    echo "$(date) - Esperando 24 horas..."
    sleep 86400  
  done
) &  

# Inicia uvicorn como proceso principal del contenedor
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
