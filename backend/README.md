# Backend

![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Google Gemini](https://img.shields.io/badge/google%20gemini-8E75B2?style=for-the-badge&logo=google%20gemini&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Redis](https://img.shields.io/badge/redis-%23DD0031.svg?&style=for-the-badge&logo=redis&logoColor=white)

## Stack Tecnológico

### Tecnologías Core

- **Framework Backend**: FastAPI - Framework web Python de alto rendimiento
- **Motor de IA**: Google Gemini - Modelo de lenguaje avanzado para análisis de seguridad
- **Contenedorización**: Docker - Despliegue consistente y escalabilidad
- **Lenguaje de Programación**: Python 3.12+

### Integraciones de Seguridad

- **API VirusTotal**: Análisis de reputación de malware y URLs
- **API AbuseIPDB**: Puntuación de confianza de abuso de IPs
- **API Censys**: Datos de escaneo de seguridad a nivel de Internet
- **Wazuh SIEM**: Gestión de información y eventos de seguridad

## Arquitectura

```
📂 app/
 ├── 📂 assets/              # Recursos estáticos y archivos de la aplicación
 ├── 📂 configuration/       # Gestión de configuración de la aplicación
 ├── 📂 constants/           # Constantes globales del sistema
 ├── 📂 enums/               # Enumeraciones y tipos definidos
 ├── 📂 providers/           # Proveedores de servicios externos (APIs de seguridad)
 ├── 📂 schemas/             # Esquemas de validación y serialización de datos
 ├── 📂 services/            # Capa de lógica de negocio y casos de uso
 ├── 📂 templates/           # Plantillas para reportes y notificaciones
 ├── 📂 tools/               # Herramientas y utilidades del sistema
 └── main.py                 # Punto de entrada de la aplicación FastAPI

📂 test/
 ├── 📂 e2e/                 # Pruebas end-to-end del flujo completo
 ├── 📂 integration/         # Pruebas de integración entre componentes
 └── 📂 unit/                # Pruebas unitarias de componentes individuales
```

## Comenzando

### Prerrequisitos

- Docker y Docker Compose
- Python 3.12+
- Claves API para servicios integrados (VirusTotal, AbuseIPDB, Censys)

### Inicio Rápido

```bash
# Clonar el repositorio
git clone <repository-url>
cd csirt-agent

# Construir la imagen
docker build -t luchin-agent:latest .

# Iniciar con Docker Container
docker run -d luchin-agent

# Acceder a la documentación de la API
http://localhost:8000/docs
```

## Alcances

- [x] Enriquecimiento de la ip
- [ ] Cacheo de ips frecuentes
- [ ] Enriquecimiento del caso con inteligencia artificial
- [ ] Generacion de reporte del caso
- [ ] Integracion con ElaticSearch
- [ ] Posibles mitigaciones
