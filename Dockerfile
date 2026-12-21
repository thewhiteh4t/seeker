FROM alpine:latest

RUN apk update && apk add --no-cache \
      bash \
      musl-dev \
      linux-headers \
      python3 \
      py3-pip \
      gcc \
      python3-dev \
      php \
      php-json \
      openssh \
    && rm -rf /var/cache/apk/*

RUN pip3 install --no-cache-dir --break-system-packages requests packaging psutil

WORKDIR /root/seeker
COPY . .

EXPOSE 8080
ENTRYPOINT ["/root/seeker/seeker.py"]
