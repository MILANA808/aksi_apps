# multi-stage minimal
FROM node:22-alpine AS base
WORKDIR /app
COPY backend ./backend
RUN cd backend && npm i
EXPOSE 3000
CMD ["node", "backend/app.js"]
