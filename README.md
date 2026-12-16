# Tarea 15

## Asignatura

- SXE

## Alumno

- Anxo Vázquez Lorenzo

## Hito 1 · Entorno y esqueleto

### Entorno

Modifico la sección del contenedor de odoo en el compose con los `bind-mounts`:

![compose](./imgs/yamlcompose.png)

En `odoo.conf` pongo esto:

![conf](./imgs/conf.png)

Después lo lanzo con `docker compose up -d` y compruebo que `odoo` lee el fichero `odoo.conf`:

![cat](./imgs/execcat.png)

Compruebo que puede ver la carpeta de `extra-addons`:

![addons](./imgs/carpeta-addons.png)

Creo una base de datos llamada `taller_dev` (sin `demo data`) y activo el modo desarrollador.

### Paso 1 - Generar el módulo con scaffold

Para generar la estructura base del módulo ejecuto el siguiente comando y compruebo con `ls`:

![auto](./imgs/auto-base.png)

### Paso 2 - Arreglar los permisos

Para arreglar los permisos ejecuto estos comandos que dan permiso al usuario del contenedor de odoo y a mi propio usuario en local:

![permisos](./imgs/permisos.png)

### Paso 3 - La carpeta del módulo es el repositorio

Creo el repositorio en github y hago `git init` en `extra-addons/parguela_reparaciones`:

![git](./imgs/git.png)

Compruebo los permisos de los archivos:

![per](./imgs/ls-la.png)

### Paso 4 - Adaptar el manifiesto

Modifico `__manifest__.py` de la siguiente forma:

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

Entro en el archivo `models.py` e indico en una clase los atributos que va a tener cada entrada:

![models](./imgs/models.png)

Después compruebo que está el `import` de models en `__init__.py`.

### Paso 2 - Los permisos

Modifico `ir.model.access.csv` para que todos los usuarios puedan acceder:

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

> PD: En el historial de commits verás Hito 2 e Hito 2 - manifest, el primero es el commit del hito y en el segundo agrego el `__manifest__.py` (se me olvidó de agregarlo con `git add` al hacer el `commit`).

## Hito 3 - Pantallas

### Paso 1 - El fichero de vistas

Abro `views/views.xml` borro todo su contenido y añado esto (define como se ve desde la interfaz):

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
<!-- VISTA LISTA -->
<record id="reparacion_view_list" model="ir.ui.view">
<field name="name">parguela.reparacion.list</field>
<field name="model">parguela.reparacion</field>
<field name="arch" type="xml">
<list>
<field name="name"/>
<field name="cliente"/>
<field name="equipo"/>
<field name="fecha_entrada"/>
<field name="estado"/>
<field name="presupuesto"/>
</list>
</field>
</record>
<!-- VISTA FORMULARIO -->
<record id="reparacion_view_form" model="ir.ui.view">
<field name="name">parguela.reparacion.form</field>
<field name="model">parguela.reparacion</field>
<field name="arch" type="xml">
<form>
<sheet>
<group>
<group string="Cliente y equipo">
<field name="name"/>
<field name="cliente"/>
<field name="equipo"/>
<field name="numero_serie"/>
</group>
<group string="Taller">
<field name="fecha_entrada"/>
<field name="estado"/>
<field name="presupuesto"/>
<field name="en_garantia"/>
</group>
  </group>
<field name="averia" placeholder="Describe la
avería que indica el cliente..."/>
</sheet>
</form>
</field>
</record>
<!-- ACCIÓN: qué se abre al pulsar el menú -->
<record id="reparacion_action" model="ir.actions.act_window">
<field name="name">Reparaciones</field>
<field name="res_model">parguela.reparacion</field>
<field name="view_mode">list,form</field>
</record>
<!-- MENÚS: raíz, categoría y opción que llama a la acción -->
<menuitem id="reparacion_menu_root" name="Taller"/>
<menuitem id="reparacion_menu_gestion" name="Gestión"
parent="reparacion_menu_root"/>
<menuitem id="reparacion_menu_reparaciones" name="Reparaciones"
parent="reparacion_menu_gestion"
action="reparacion_action"/>
</odoo>
```

> Para verificar que el xml es correcto lo paso por un XML validator https://jsonformatter.org/xml-validator

### Paso 2 - Actualizar y probar

Actualizo únicamente el módulo desde odoo (desde Aplicaciones), no reinicio el contenedor.

Una vez actualizado, entro en la sección de `Taller` pulso `Nuevo` e intento guardar sin un cliente, compruebo que no me deja.

![nuevo-taller](./imgs/nuevo-taller.png)

A continuación creo las reparaciones indicadas:

![reparación1](./imgs/rep001.png)

![repa](./imgs/reparaciones-creadas.png)

## Hito 4 - Búsqueda y ciclo

### Paso 1 - La vista de búsqueda

En `views.xml` añado lo siguiente antes de la acción (para el menú de búsqueda):

![busqueda](./imgs/viewbusqueda.png)

> Para verificar que el xml es correcto lo paso por un XML validator https://jsonformatter.org/xml-validator

Una vez cambiado actualizo el módulo y el navegador, después pruebo a buscar `HW001` por Número de serie.

![numserie](./imgs/numserie.png)

Filtro la búsqueda por `Pendientes` y agrupo por `estado`:

![pendientes](./imgs/pendientes-estado.png)

### Paso 2 - Desinstalar y volver a instalar

Desinstalo el módulo desde aplicaciones y compruebo que ya no existe la tabla de reparaciones:

![tabla](./imgs/tablaeliminada.png)

También compruebo que ya no aparece el taller instalado en odoo.

![odoo](./imgs/taller-odoo.png)

Instalo de nuevo el módulo y compruebo que no aparecen las reparaciones anteriormente creadas.

![taller](./imgs/taller-vacio.png)

Creo de nuevo la reparación `REP-001`:

![recreada](./imgs/rep-recreada.png)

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

    Modificaciones y uso: Solo lo utilicé para saber que hace esa variable








