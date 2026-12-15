# Portafolio — Juan Manuel Peña Usuga

Portafolio web personal de **Juan Manuel Peña Usuga**, estudiante de Ingeniería Informática (8.º semestre) en el Politécnico Colombiano Jaime Isaza Cadavid.

**Sitio en vivo:** https://juansito17.github.io

---

## Proyectos

| Proyecto | Descripción | Tecnologías principales | Código |
| :--- | :--- | :--- | :--- |
| **SeñaCol** | Sistema bidireccional de Lengua de Señas Colombiana (LSC) para atención al público. Reconoce 126 señas con un Transformer sobre puntos de MediaPipe (93,7 % top-1 y 98,5 % top-5 con 16 personas no vistas, en CPU) y responde mediante un avatar 3D. | Python, PyTorch, MediaPipe, FastAPI, React 19, TypeScript, three.js, three-vrm | Privado *(en curso)* |
| **Editor académico con IA** | Editor de documentos académicos con asistente de herramientas: búsqueda web, resolución de DOI y verificación de referencias en Crossref, corrección de citas y exportación a Word (APA 7, IEEE, IEEE 830 e IEEE 829). | Next.js, TypeScript, AI SDK, Gemini, OpenAI, Ollama, Vitest | [juansito17/Editor_WORD](https://github.com/juansito17/Editor_WORD) |
| **WarpSymbolic** | Regresión simbólica con programación genética en GPU: evoluciona poblaciones de fórmulas en paralelo y entrega expresiones en SymPy con API estilo scikit-learn y evaluación con SRBench. | Python, PyTorch, CUDA, C++, pytest | [juansito17/RegresionSimbolica-PG](https://github.com/juansito17/RegresionSimbolica-PG) |
| **UrabáGo** | Plataforma de pedidos y domicilios en tiempo real con cuatro roles (cliente, comercio, repartidor y administrador) con seguimiento por mapas y WebSockets. | React Native, Expo, React, Node.js, Express, Socket.io, PostgreSQL, PostGIS | Privado |
| **N reinas en GPU** | Solucionadores en CUDA y estimadores por muestreo (SIS y AMS) para el conteo de soluciones de N reinas (OEIS A000170) y nightriders (OEIS A190393). | CUDA, Python | Privado |

---

## Estructura

```text
.
├── index.html                        # Sitio completo en HTML y CSS sin dependencias externas ni rastreadores
├── img/                              # Capturas y animaciones de SeñaCol (con versiones *-quieto.png para movimiento reducido)
├── scripts/actualizar_actividad.py   # Generador del calendario y cifras de actividad en GitHub
└── .nojekyll                         # Desactiva el procesamiento Jekyll en GitHub Pages
```

## Uso local

Abre `index.html` directamente en el navegador o levanta un servidor estático desde esta carpeta:

```bash
python -m http.server 8000
```

Luego visita `http://localhost:8000`.

## Actualizar actividad de GitHub

La sección **Actividad en GitHub** está incrustada como HTML estático dentro de `index.html` (entre `<!-- actividad:inicio -->` y `<!-- actividad:fin -->`) para evitar peticiones externas desde el navegador.

Con `gh` (GitHub CLI) autenticado en la cuenta, ejecuta:

```bash
python scripts/actualizar_actividad.py
```

Después haz commit y sube los cambios de `index.html`.

## Créditos

- **Datos de entrenamiento y prueba de SeñaCol:** corpus LSC50, LSC-54 y LSC70 de Lengua de Señas Colombiana.
- **Avatar 3D:** personaje creado con MPFB2 (MakeHuman).
