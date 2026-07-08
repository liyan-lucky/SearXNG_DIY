FROM searxng/searxng:latest

COPY settings.yml /etc/searxng/settings.yml

RUN sed -i 's/limiter: true/limiter: false/g' /etc/searxng/settings.yml 2>/dev/null || true
