# -------------------------------
# Etapa 1: Instalación y build
# -------------------------------
FROM node:20-alpine AS builder

WORKDIR /app

# Copiar package.json y lockfile primero para aprovechar la caché
COPY package.json package-lock.json* pnpm-lock.yaml* yarn.lock* ./

# Instalar dependencias
RUN \
  if [ -f package-lock.json ]; then npm ci; \
  elif [ -f pnpm-lock.yaml ]; then npm install -g pnpm && pnpm install; \
  elif [ -f yarn.lock ]; then yarn install --frozen-lockfile; \
  else echo "No lockfile found." && exit 1; \
  fi

# Copiar el resto de archivos
COPY . .

# Construir el proyecto (Next.js 14)
RUN npm run build

# -------------------------------
# Etapa 2: Imagen final
# -------------------------------
FROM node:20-alpine AS runner

WORKDIR /app

ENV NODE_ENV=production
ENV PORT=3000

# Solo copiar lo necesario desde el builder
COPY --from=builder /app/public ./public
COPY --from=builder /app/.next ./.next
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./
COPY --from=builder /app/next.config.mjs ./

# En Next.js 14 (con App Router), necesitas también:
COPY --from=builder /app/app ./app
# o si aún usas pages:
# COPY --from=builder /app/pages ./pages

# Exponer el puerto que usa Next.js
EXPOSE 3000

# Comando de inicio
CMD ["npm", "start"]
