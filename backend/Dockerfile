# Usamos Python 3.12 slim
FROM python:3.12-slim

# Establecemos el directorio de trabajo
WORKDIR /backend

# Copiamos el archivo de dependencias
COPY requirements.txt ./

# Instalamos dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el código fuente
COPY ./app /backend/app
COPY ./database /backend/database

# Copiamos el script de arranque
COPY start.sh /backend/start.sh

# Hacemos ejecutable start.sh
RUN chmod +x /backend/start.sh

# Exponemos el puerto de la aplicación
EXPOSE 8000

# Comando de arranque
CMD ["/backend/start.sh"]
