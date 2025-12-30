#!/bin/bash

# Создаём директорию для privilege separation
mkdir -p /run/sshd

# Экспортируем локали (на всякий случай)
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8

# Запускаем sshd в режиме foreground с логами
exec /usr/sbin/sshd -D -e