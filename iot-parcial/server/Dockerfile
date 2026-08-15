FROM eclipse-mosquitto:2

USER root

RUN apk add --no-cache python3 py3-pip

RUN pip3 install --break-system-packages paho-mqtt

COPY subscriber.py /app/subscriber.py

COPY start.sh /app/start.sh

RUN chmod +x /app/start.sh

CMD ["/app/start.sh"]