# Tarea 15

## Asignatura

- SXE

## Alumno

- Anxo Vázquez Lorenzo

## Hito 1 · Entorno y esqueleto

### Entorno

Modifico la sección del contenedor de odoo en el compose:

![compose](./imgs/yamlcompose.png)

En `odoo.conf` pongo esto:

![conf](./imgs/conf.png)

Después lo lanzo con `docker compose up -d` y compruebo que `odoo` lee el fichero `odoo.conf`:

![cat](./imgs/execcat.png)

Compruebo que puede ver la carpeta de `extra-addons`:

![addons](./imgs/carpeta-addons.png)

Creo una base de datos llamada `taller_dev` (sin `demo data`) y activo el modo desarrollador.

### Paso 1 - Generar el módulo con scaffold

Para generar la estructura ejecuto el siguiente comando y compruebo con `ls`:

![auto](./imgs/auto-base.png)

### Paso 2 - Arreglar los permisos

Para arreglar los permisos ejecuto estos comandos:

![permisos](./imgs/permisos.png)

### Paso 3 - La carpeta del módulo es el repositorio

Creo el repositorio en github y hago git init en `extra-addons/parguela_reparaciones`:

![git](./imgs/git.png)

Compruebo los permisos de los archivos:

![per](./imgs/ls-la.png)

### Paso 4 - Adaptar el manifiesto

Modifico `__manifest__.py`:

![manifiesto](./imgs/manifest.png)

### Paso 5 - Instalarlo

Al intentar entrar a `odoo` y comprobar si existe el módulo de reparaciones no aparece, para solucionarlo modifico el `compose.yaml` con la variable `ODOO_RC`:

> La variable de entorno `ODOO_RC` define la ruta al archivo de configuración de Odoo dentro del contenedor (mira la sección de `incidencias` y `uso de IA`)

```yaml
  odoo:
    image: odoo:${ODOO_TAG}
    depends_on:
      db:
        condition: service_healthy
    environment:
      HOST: db
      USER: ${POSTGRES_USER}
      PASSWORD: ${POSTGRES_PASSWORD}
      ODOO_RC: /etc/odoo/odoo.conf
    ports:
      - "${ODOO_PORT}:8069"
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ./config:/etc/odoo
      - ./extra-addons:/mnt/extra-addons
    restart: unless-stopped
```

Al recrear el contenedor compruebo que ahora sale el módulo después de darle a `Actualizar lista de aplicaciones`:

![reparaciones](./imgs/reparaciones.png)

## Hito 2 - Modelo

### Paso 1 - La clase

Entro en el archivo `models.py` y pongo lo siguiente:

![models](./imgs/models.png)

Después compruebo que está el import de models en `__init__.py`.

### Paso 2 - Los permisos

Modifico `ir.model.access.csv` para que se vea así:

![model-access](./imgs/model-access.png)

Y quito el comentario de `__manifest__.py`:

```python
{
'name': 'ParguelaPlus Reparaciones',
'summary': 'Registro de los equipos que entran al taller',
'author': 'Anxo Vázquez Lorenzo',
'category': 'Services',
'version': '19.0.1.0.0',
'license': 'LGPL-3',
'depends': ['base'],
'data': [
'security/ir.model.access.csv', #descomento esto
'views/views.xml',
'views/templates.xml',
],
'demo': [
'demo/demo.xml',
],
'application': True,
}
```

### Paso 3 - Cargar los cambios

Reinicio el contenedor de odoo con `docker restart` y actualizo el módulo en odoo.

Compruebo que no aparecen errores en los `logs` del contenedor:

```shell
docker logs --tail=50 tarea15-sxe-odoo-1
```

### Paso 4 - Comprobar la tabla

Miro las columnas de la tabla desde `PGAdmin`:

![columnas](./imgs/columnas-db.png)

En `Ajustes → Técnico → Estructura de la base de datos → Modelos` (con el modo desarrollador) busco el `parguela.reparacion` y miro la ficha:

![tecnico](./imgs/tecnico.png)

## Incidencias

| Síntoma | Causa | Solución |
| :--- | :--- | :--- |
| No aparece el módulo de reparaciones (Hito 1) | Falta de la variable de entorno `ODOO_RC` | Añadirla al compose y recrear el contenedor |


## Uso de IA

- Gemini - Hito 1: No aparece el módulo de reparaciones

    Prompt: Acabo crear un módulo propio de odoo pero no aparece en la lista de aplicaciones, este es mi compose (adjunto `compose.yml`)

    Modificaciones y uso: Hice lo que me dijo y agregé la variable `ODOO_RC`

- Gemini - Hito 1: Utilidad `ODOO_RC`

    Prompt: ¿Qué hace la variable de entorno `ODOO_RC`?

    Modificaciones y uso: Sólo lo utilice para saber que hace esa variable








