# GUIKI- CSIRT Agent

## Objetivo

La Guiki es una plataforma inteligente de automatización de ciberseguridad diseñada para optimizar las operaciones de los Equipos de Respuesta a Incidentes de Seguridad Informática (CSIRT). El sistema integra múltiples fuentes de inteligencia de amenazas, realiza análisis de seguridad automatizados y aprovecha la IA para proporcionar capacidades integrales de respuesta a incidentes.

## Arquitectura

![Arquitectura](documentation/Arquitectura.png)

### Tecnologías

<!-- Python -->
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" width="30"> 

<!-- Next.js -->
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/nextjs/nextjs-original.svg" alt="Next.js" width="30"> 

<!-- TypeScript -->
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/typescript/typescript-original.svg" alt="TypeScript" width="30"> 

<!-- React -->
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/react/react-original.svg" alt="React" width="30"> 

<!-- Nginx -->
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/nginx/nginx-original.svg" alt="Nginx" width="30"> 

<!-- Docker -->
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/docker/docker-original.svg" alt="Docker" width="30"> 


## Despliegue


```bash
# Clonar el repositorio
git clone https://gitlab.unc.edu.ar/csirt/csirt-agent
cd csirt-agent

# Construir las imagenes
docker compose build

# Iniciar con Docker compose
docker compose run

# Acceder a la pagina principal
http://localhost:3000
```

### Prerrequisitos

- Docker y Docker Compose
- Python 3.12+
- Node.js 20+
- Claves API para servicios integrados (VirusTotal, AbuseIPDB, Censys, WhatCMS, WPScan)

_Las API se pueden utilizar en forma de prueba creando una nueva cuenta_

## Características Principales

- **Inteligencia de Amenazas Multi-fuente**: Integración con múltiples plataformas de seguridad.
- **Análisis Potenciado por IA**: Integración con Google Gemini para evaluación inteligente de amenazas
- **Perfilado de Hosts Externos**: Análisis integral de direcciones IP y hosts sospechosos

## Integraciones
- **VirusTotal**: Analiza archivos, URLs e IPs para detectar malware y amenazas.

- **AbuseIPDB**: Evalúa la reputación de direcciones IP basándose en reportes de abuso.

- **Censys**: Mapea servicios y dispositivos expuestos en Internet, incluyendo certificados y puertos abiertos.

- **Wazuh**: Monitorea sistemas y logs para detectar amenazas, malware y cambios sospechosos.

- **WhatCMS:** Detecta qué CMS (Content Management System) utiliza un sitio web y su versión.

- **WPScan**: Escanea sitios web WordPress para detectar vulnerabilidades conocidas, plugins y temas inseguros.
