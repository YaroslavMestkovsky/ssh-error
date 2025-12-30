FROM python:3.6

ENV DEBIAN_FRONTEND=noninteractive
RUN apt update && apt upgrade -y
RUN apt-get install -y locales openssh-server sudo

# Генерация UTF-8 локали
RUN sed -i -e 's/# en_US.UTF-8 UTF-8/en_US.UTF-8 UTF-8/' /etc/locale.gen && \
    locale-gen en_US.UTF-8

ENV LANG=en_US.UTF-8 \
    LANGUAGE=en_US:en \
    LC_ALL=en_US.UTF-8 \
    PYTHONIOENCODING=utf-8

# Автоматическая установка локали для всех сессий
RUN echo 'export LC_ALL=en_US.UTF-8' > /etc/profile.d/utf8.sh && \
    echo 'export LANG=en_US.UTF-8' >> /etc/profile.d/utf8.sh && \
    chmod +x /etc/profile.d/utf8.sh

RUN useradd -m -d /home/dockerenv -s /bin/bash dockerenv && \
    echo 'dockerenv:zak' | chpasswd && \
    adduser dockerenv sudo

RUN mkdir /app
