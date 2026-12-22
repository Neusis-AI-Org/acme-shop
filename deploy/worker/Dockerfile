# The order worker: takes paid orders off the queue and calls the payment provider.
FROM node:24
WORKDIR /worker
COPY package*.json ./
RUN npm ci --omit=dev --ignore-scripts
COPY . .
ARG PAYMENT_API_KEY
ENV PAYMENT_API_KEY=$PAYMENT_API_KEY
CMD ["node", "worker.js"]
