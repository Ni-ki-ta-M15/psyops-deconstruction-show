FROM python:3.12-alpine
WORKDIR /app
COPY server.py .
COPY site ./site
ENV PORT=8080 NO_BROWSER=1
EXPOSE 8080
CMD ["python", "server.py"]
