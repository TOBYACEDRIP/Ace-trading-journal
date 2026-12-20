FROM node:22-bookworm-slim
WORKDIR /app
ENV NODE_ENV=production
COPY package.json package-lock.json ./
RUN npm ci --omit=dev
COPY bin ./bin
COPY src ./src
COPY public ./public
COPY presets ./presets
COPY docs/ONBOARDING.md ./docs/ONBOARDING.md
ENV JOURNAL_DATA_DIR=/data PORT=8080
EXPOSE 8080
CMD ["node", "bin/cli.js", "serve"]
