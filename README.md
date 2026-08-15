# README — Proyecto IoT con Docker y MQTT

## Descripción

Este proyecto corresponde a una práctica de **Internet de las Cosas (IoT)** en la que se implementa una arquitectura contenerizada utilizando **Docker, Docker Compose, Python, MQTT y Eclipse Mosquitto**.

La solución simula tres dispositivos IoT independientes:

* Sensor de temperatura.
* Sensor de humedad.
* Sensor de iluminación.

Cada sensor genera valores automáticamente y publica la información mediante el protocolo MQTT en un topic diferente. Un servidor central ejecuta el broker **Eclipse Mosquitto** y un suscriptor en Python encargado de recibir y mostrar las mediciones en tiempo real.

---

## Objetivo

Construir una solución IoT basada en contenedores que permita:

* Ejecutar tres dispositivos IoT simulados.
* Utilizar MQTT como protocolo de comunicación.
* Implementar Eclipse Mosquitto como broker.
* Publicar datos en topics independientes.
* Recibir las mediciones desde un servidor central.
* Comprobar la independencia de los sensores.
* Verificar la recuperación automática de la comunicación después de reiniciar la solución.

---

## Tecnologías utilizadas

* Docker Desktop
* Docker Compose
* Python 3
* Eclipse Mosquitto
* MQTT
* Paho MQTT
* Visual Studio Code
* PowerShell

---

## Arquitectura

La solución está formada por cuatro contenedores:

| Contenedor        | Función                       | Topic             |
| ----------------- | ----------------------------- | ----------------- |
| `iot-temperatura` | Genera temperatura simulada   | `iot/temperatura` |
| `iot-humedad`     | Genera humedad simulada       | `iot/humedad`     |
| `iot-sensor3`     | Genera valores de iluminación | `iot/sensor3`     |
| `iot-server`      | Broker Mosquitto + Subscriber | `iot/#`           |

Flujo general:

```text
Sensor Temperatura ──┐
                     │
Sensor Humedad ──────┼── MQTT ──> iot-server
                     │                │
Sensor Luz ──────────┘                ↓
                               Eclipse Mosquitto
                                      │
                                      ↓
                                subscriber.py
                                      │
                                      ↓
                                  Consola
```

---

## Estructura del proyecto

```text
iot-parcial/
│
├── docker-compose.yml
│
├── mosquitto/
│   └── mosquitto.conf
│
├── sensor_temperatura/
│   ├── Dockerfile
│   └── sensor.py
│
├── sensor_humedad/
│   ├── Dockerfile
│   └── sensor.py
│
├── sensor_3/
│   ├── Dockerfile
│   └── sensor.py
│
└── server/
    ├── Dockerfile
    ├── subscriber.py
    └── start.sh
```

---

## Topics MQTT

Los dispositivos utilizan los siguientes topics:

```text
iot/temperatura
iot/humedad
iot/sensor3
```

El servidor se suscribe a:

```text
iot/#
```

De esta manera puede recibir los mensajes enviados por todos los sensores.

---

## Ejemplos de mensajes

### Temperatura

```json
{
  "sensor": "temperatura",
  "valor": 25.6,
  "unidad": "C"
}
```

### Humedad

```json
{
  "sensor": "humedad",
  "valor": 59.3,
  "unidad": "%"
}
```

### Iluminación

```json
{
  "sensor": "luz",
  "valor": 667,
  "unidad": "lux"
}
```

---

## Configuración de Mosquitto

El archivo:

```text
mosquitto/mosquitto.conf
```

contiene:

```conf
listener 1883 0.0.0.0
allow_anonymous true
```

Esto permite que los sensores ubicados en otros contenedores puedan conectarse al broker mediante el puerto MQTT `1883`.

---

## Requisitos

Antes de ejecutar el proyecto es necesario tener instalado:

* Docker Desktop
* Docker Compose
* WSL 2 en Windows
* Git, si se desea clonar el repositorio

Para comprobar Docker:

```bash
docker --version
```

Para comprobar Docker Compose:

```bash
docker compose version
```

---

## Ejecución

Clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

Entrar al directorio:

```bash
cd iot-parcial
```

Construir y ejecutar los contenedores:

```bash
docker compose up --build
```

También puede ejecutarse en segundo plano:

```bash
docker compose up -d
```

---

## Verificar los contenedores

Ejecutar:

```bash
docker compose ps
```

El resultado esperado debe mostrar los cuatro servicios activos:

```text
iot-humedad       Up
iot-sensor3       Up
iot-server        Up
iot-temperatura   Up
```

---

## Visualizar los mensajes MQTT

Para observar los mensajes recibidos por el servidor:

```bash
docker compose logs -f iot-server
```

Ejemplo:

```text
Servidor conectado al broker MQTT
Suscrito a: iot/#

2026-08-15 05:49:20 | iot/humedad |
{"sensor": "humedad", "valor": 59.3, "unidad": "%"}

2026-08-15 05:49:21 | iot/temperatura |
{"sensor": "temperatura", "valor": 25.0, "unidad": "C"}

2026-08-15 05:49:24 | iot/sensor3 |
{"sensor": "luz", "valor": 667, "unidad": "lux"}
```

Para salir del seguimiento de logs:

```text
Ctrl + C
```

---

## Prueba de independencia de los sensores

Para comprobar que un dispositivo puede detenerse sin afectar los demás:

```bash
docker compose stop iot-temperatura
```

Después:

```bash
docker compose ps -a
```

Resultado esperado:

```text
iot-humedad       Up
iot-sensor3       Up
iot-server        Up
iot-temperatura   Exited
```

Esto demuestra que la arquitectura permite que los demás dispositivos continúen operando aunque uno de ellos se detenga.

---

## Prueba de recuperación

Para detener completamente la solución:

```bash
docker compose down
```

Para iniciar nuevamente:

```bash
docker compose up -d
```

Verificar:

```bash
docker compose ps
```

Y comprobar la recuperación de MQTT:

```bash
docker compose logs -f iot-server
```

Después del reinicio, los tres sensores deben volver a enviar información automáticamente.

---

## Comandos principales

```bash
docker compose up --build

docker compose build --no-cache

docker compose up -d

docker compose ps

docker compose ps -a

docker compose logs -f iot-server

docker compose stop iot-temperatura

docker compose down
```

---

## Resultados

El proyecto logró ejecutar satisfactoriamente cuatro contenedores independientes y establecer comunicación entre tres dispositivos IoT y un servidor central mediante MQTT.

Los sensores generan información automáticamente y publican sus valores utilizando topics diferentes.

También se comprobó que:

* Los cuatro contenedores pueden ejecutarse simultáneamente.
* Mosquitto recibe conexiones desde los sensores.
* El servidor recibe información de los tres dispositivos.
* Un sensor puede detenerse sin afectar los demás.
* La solución recupera automáticamente la comunicación después de un reinicio.

---

## Autor

**Kendra Carvajal**

Proyecto académico de la asignatura **Internet de las Cosas**.

---

## Estado del proyecto

**Completado ✅**

* 4 contenedores Docker funcionando.
* 3 sensores IoT publicando información.
* Broker MQTT operativo.
* Comunicación MQTT validada.
* Independencia de dispositivos comprobada.
* Recuperación después del reinicio comprobada.

