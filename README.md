# juansito17.github.io

Portafolio de Juan Manuel Peña Úsuga, estudiante de Ingeniería Informática en el Politécnico Colombiano Jaime Isaza Cadavid.

Presenta como proyecto destacado **SeñaCol**, un sistema para que una persona sorda y un funcionario de atención al público conversen en Lengua de Señas Colombiana. Reconoce 126 señas con un Transformer sobre puntos de MediaPipe, con 93,7 % de acierto con 16 personas que el modelo nunca vio, y responde con un avatar 3D. Debajo vienen otros cuatro proyectos: un [editor académico con asistente de IA](https://github.com/juansito17/Editor_WORD); [WarpSymbolic](https://github.com/juansito17/RegresionSimbolica-PG), que hace regresión simbólica en GPU; UrabáGo, una plataforma de domicilios; y N reinas en GPU. Al final van la experiencia y la formación. El código del editor y el de WarpSymbolic están en GitHub. El de SeñaCol, UrabáGo y N reinas es privado, así que de ellos la página solo muestra resultados e imágenes.

Página: https://juansito17.github.io

## Archivos

- `index.html`: la página entera, en HTML y CSS, sin dependencias externas ni rastreadores.
- `img/`: capturas y animaciones de SeñaCol. Cada GIF tiene un `-quieto.png` que se muestra a quien prefiere menos movimiento o pausa las animaciones.
- `.nojekyll`: GitHub Pages sirve los archivos tal cual, sin procesarlos con Jekyll.

## Actualizar la actividad de GitHub

La sección «Actividad en GitHub» es una foto fija dentro de `index.html`, así que la página no hace peticiones a GitHub. Contiene las cifras, el calendario del último año y la tabla por mes. Para actualizarla, ten `gh` con la sesión iniciada en tu cuenta y ejecuta desde esta carpeta:

```
python scripts/actualizar_actividad.py
```

El script reescribe lo que hay entre `<!-- actividad:inicio -->` y `<!-- actividad:fin -->`. Después sube el cambio de `index.html`.

## Verla en local

Abre `index.html` en el navegador o, desde esta carpeta:

```
python -m http.server 8000
```

y entra a http://localhost:8000.

## Créditos

- Datos de entrenamiento y prueba: corpus LSC50, LSC-54 y LSC70 de Lengua de Señas Colombiana.
- Personaje del avatar hecho con MPFB2 (MakeHuman).
