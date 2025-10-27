# Etapa base
FROM python:3.11-slim

# Evita prompts interativos e habilita logs em tempo real
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

# Diretório de trabalho
WORKDIR /app

# Instalar dependências do sistema necessárias para o Whisper
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg build-essential curl && \
    rm -rf /var/lib/apt/lists/*

# Copiar dependências
COPY requirements.txt .

# Instalar dependências Python
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copiar código da aplicação
COPY . .

# Expor porta do Gradio
EXPOSE 7860

# Comando padrão
CMD ["python", "app/run.py"]
