# Examen Interciclo - Subtotal de un pedido
Matias Sinchi
Aplicación con dos servicios en Python (Flask):

- **entrada** (puerto 8000, publicado en el host como 8080): recibe cantidad y precio y le pide el cálculo a procesador.
- **procesador** (puerto 5000, no publicado): calcula subtotal = cantidad x precio.

## Requisitos

- Docker y Docker Compose
- curl o un navegador

## Ejecución

```
docker compose up --build
```

Para ver que los dos servicios están corriendo:

```
docker compose ps
```

Para detener:

```
docker compose down
```

## Prueba

```
curl "http://localhost:8080/subtotal?cantidad=3&precio=4"
```

Resultado:

```
{"cantidad":3.0,"precio":4.0,"subtotal":12.0}
```

Para probar con otros valores se cambian `cantidad` y `precio` en la URL, por ejemplo:

```
curl "http://localhost:8080/subtotal?cantidad=5&precio=2.5"
```

También se puede abrir la URL en el navegador.

## Recorrido de la solicitud

1. El cliente hace la petición a `localhost:8080/subtotal`.
2. Docker pasa la petición del puerto 8080 del host al puerto 8000 del contenedor entrada.
3. entrada llama por HTTP a `http://procesador:5000/calcular` usando el nombre del servicio de Compose.
4. procesador calcula el subtotal y responde en JSON.
5. entrada le devuelve esa respuesta al cliente.

## Pregunta: ¿qué pasa si entrada usa localhost para llamar a procesador?

Cada contenedor tiene su propia fracción de red, dentro del contenedor entrada es muestra el localhost de este el cual apunta solo al de la entrada, no al procesado y como el de entrada solo escucha el port 5000 es como un aisalmiento y da conexión rechazada y no se publica en el host también 