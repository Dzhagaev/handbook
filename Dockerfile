# syntax=docker/dockerfile:1.7

# ---- build ----------------------------------------------------------------
FROM node:22-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci --no-audit --no-fund
COPY . .
# tokens → contrast gate → astro build (output: /app/site)
RUN npm run build

# ---- runtime --------------------------------------------------------------
FROM nginxinc/nginx-unprivileged:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
# Astro builds with base '/handbook', so the files are served from that sub-directory.
COPY --from=build --chown=101:101 /app/site /usr/share/nginx/html/handbook
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD wget -q --spider http://127.0.0.1:8080/handbook/ || exit 1
