# Perfil GitHub 2.0 — instalación

Este paquete corresponde a `Andres3105/Andres3105`, **no** a `Andres3105.github.io`. No requiere GitHub Pages ni Astro. Conserva el historial Git existente; no borres la carpeta `.git`.

1. Clona el repositorio si aún no lo tienes: `git clone https://github.com/Andres3105/Andres3105.git`.
2. Copia el contenido del ZIP a la raíz de ese repositorio (incluye la carpeta oculta `.github`). Reemplaza `README.md` y conserva cualquier archivo ajeno a este diseño. Los antiguos SVG ya no referenciados pueden eliminarse después de revisar sus usos.
3. Ejecuta `git status`, `git add .`, `git commit -m "feat: redesign GitHub profile"`, `git push origin main`.
4. En GitHub, abre Actions > Actualizar estadísticas del perfil. El primer push que incluye los scripts y workflow ya dispara la actualización. También puedes pulsar Run workflow.
5. Revisa que el workflow termine correctamente. En caso de permisos insuficientes, revisa Settings > Actions > General y las restricciones de escritura de la rama principal. El workflow declara `contents: write`; el token automático no requiere configuración manual en condiciones normales. La visibilidad de contribuciones privadas depende del token y de GitHub. No agregues tokens al repositorio.

La actualización está programada diariamente a las 11:23 UTC (06:23 Colombia); GitHub puede retrasar o desactivar las ejecuciones programadas en repositorios inactivos. El workflow solo publica los SVG estadísticos, no despliega ningún sitio web. Si hay un error de API, conserva los últimos SVG válidos.

## Mantenimiento local (opcional)

Python 3.10+ y biblioteca estándar, sin pip ni Node. Desde la raíz:

```
python scripts/design.py
python scripts/build_readme.py
```

Para refrescar estadísticas localmente, usa la variable de entorno `GH_TOKEN` con un token autorizado y ejecuta `python scripts/generate_stats.py`. Nunca lo guardes en archivos versionados. `--placeholder` restaura las tarjetas de espera, por lo que no se debe usar para una actualización normal.

Cada gráfico tiene variantes ES/EN y dark/light. Los SVG usan SMIL para paquetes de datos y pulsos; CSS para aparición y cursor, con estilos para movimiento reducido. No contienen JavaScript, fuentes remotas ni peticiones externas. GitHub puede variar el soporte según cliente y navegador.

Los diagramas ilustran conceptos, no topologías verificadas. La animación de contribuciones recorre el calendario real sin simular contribuciones adicionales. El mapa en relieve es una representación esquemática por nivel, no un gráfico 3D interactivo. Las tarjetas de estadísticas incluidas esperan la primera ejecución con datos reales. No se agregaron correo, LinkedIn o URLs individuales de proyectos sin confirmación. En su lugar se enlaza el listado de repositorios y el portafolio.
