<!-- Profile 5.0 · self-contained SVGs · scripts/build_readme.py -->

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-es-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-es-light.svg">
  <img width="100%" src="assets/header-es-dark.svg" alt="Andrés Bohórquez · Backend Developer">
</picture>

<a href="#stack"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav1-es-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/nav1-es-light.svg"><img width="23%" src="assets/nav1-es-dark.svg" alt="Stack"></picture></a>
<a href="#experiencia"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav2-es-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/nav2-es-light.svg"><img width="23%" src="assets/nav2-es-dark.svg" alt="Experiencia"></picture></a>
<a href="#proyectos"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav3-es-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/nav3-es-light.svg"><img width="23%" src="assets/nav3-es-dark.svg" alt="Proyectos"></picture></a>
<a href="#contacto"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav4-es-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/nav4-es-light.svg"><img width="23%" src="assets/nav4-es-dark.svg" alt="Contacto"></picture></a>

**Español** · [English](README.en.md)

[Portafolio](https://andres3105.github.io/) · [GitHub](https://github.com/Andres3105) · Bogotá, Colombia

</div>

### Sobre mí

Tecnólogo en Análisis y Desarrollo de Software e Ingeniero de Sistemas en formación. Desarrollo soluciones backend con **C# y .NET**, integraciones con **APIs REST y RabbitMQ**, procedimientos almacenados en **SQL Server** y automatización de despliegues con **PowerShell**. También tengo experiencia en automatización de pruebas y gobierno de datos. Aprendo rápido, trabajo en equipo y comunico con claridad.

> *La disciplina y la constancia superan al talento.*

<br>

<a name="stack"></a>

### Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-es-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stack-es-light.svg">
  <img width="100%" src="assets/stack-es-dark.svg" alt="Tecnologías agrupadas">
</picture>

<details>
<summary>Ver el detalle</summary>

- **Lenguajes:** C#, Java, JavaScript, HTML, CSS.
- **Frameworks:** .NET, Angular.
- **Bases de datos:** SQL Server, MySQL.
- **Integración:** APIs REST, RabbitMQ, PowerShell.
- **Testing y automatización:** Selenium WebDriver, Azure DevOps, n8n.
- **Herramientas:** Git, GitHub, Visual Studio, Excel.
- **Proyectos personales:** Python (Flask), PHP (Laravel), React, Docker.
- **Metodologías:** Scrum, casos de prueba, trazabilidad.

</details>

<br>

<a name="experiencia"></a>

### Experiencia

#### Sistran Colombia S.A. · Analista Programador
**Abr 2026 — Nov 2026**

- Participé en la adaptación del componente de facturación electrónica de SBS Seguros, integrando a Estupendo con C#, .NET Framework y .NET 8.
- Desarrollé y adapté librerías y workers con APIs REST y RabbitMQ; escribí procedimientos almacenados y scripts T-SQL para extracción y validación según cada modalidad de facturación.
- Creé herramientas PowerShell para instalar, configurar y desinstalar aplicaciones, servicios Windows y sitios en IIS.
- Realicé pruebas de integración, depuración con logs y control de cambios con Git y Azure DevOps.

`C#` · `.NET 8` · `RabbitMQ` · `SQL Server` · `PowerShell` · `UBL 2.1` · `Azure DevOps`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-es-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/pipeline-es-light.svg">
  <img width="100%" src="assets/pipeline-es-dark.svg" alt="Diagrama conceptual de facturación electrónica">
</picture>

Construí desde cero el XML de factura electrónica bajo **UBL 2.1** y los requisitos de la **DIAN**, con mapeo de DTO y validación de XML y JSON. Los workers procesan de forma asíncrona, consultan estados, manejan excepciones y reintentan; los datos salen de procedimientos almacenados de SQL Server. El diagrama es una representación conceptual, no documentación interna de la empresa.

<details>
<summary>Experiencia anterior</summary>

#### Sistran Colombia S.A. · Estudiante de Programación
**Nov 2024 — Oct 2025**

- Desarrollo con enfoque en APIs REST y automatizaciones en n8n; gestión de ramas, merges y pull requests en Git.
- Automaticé pruebas en C# integradas con Azure DevOps, ejecución iterativa de casos y reportes automáticos; pruebas con Selenium WebDriver en Visual Studio.
- Documenté casos de prueba, historias de usuario, tareas y bugs en Azure DevOps.

`C#` · `Selenium` · `Azure DevOps` · `n8n` · `Git`

#### Banco Popular S.A. · Practicante Gobierno de Datos
**Dic 2023 — Jun 2024**

- Actualicé archivos de referencia y mantuve la calidad de datos según las reglas establecidas.
- Apoyé la actualización del modelo de gobierno de información, preparé informes de calidad con tableros y colaboré en pruebas de datos críticos con líderes de dominio.

`Calidad de datos` · `Gobierno de datos` · `Tableros` · `Excel`

</details>

<br>

<a name="proyectos"></a>

### Proyectos

Una selección de mis repositorios públicos en GitHub. Cada tarjeta enlaza a su repositorio.

El mismo CRUD de productos construido dos veces: primero como app Flask con sus propias vistas y luego como frontend React separado de una API REST.

<a href="https://github.com/Andres3105/Tienda_Tecnologia_Monolitica">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/proj1-es-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/proj1-es-light.svg">
  <img width="100%" src="assets/proj1-es-dark.svg" alt="Tienda tecnológica con Flask y Jinja2 (monolito)">
</picture>
</a>

<details>
<summary>¿Cómo funciona?</summary>

1. El navegador pide `/productos` a la app Flask.
2. `ProductoDAO` consulta SQLite y arma objetos `ProductoDTO`.
3. Jinja2 genera el HTML en el servidor y lo devuelve.
4. Crear, editar y eliminar usan rutas de la misma app.

</details>

<a href="https://github.com/Andres3105/Tienda_Tecnologia_Microservicios">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/proj2-es-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/proj2-es-light.svg">
  <img width="100%" src="assets/proj2-es-dark.svg" alt="Tienda tecnológica con React y Flask">
</picture>
</a>

<details>
<summary>¿Cómo funciona?</summary>

1. React (axios) llama a la API Flask en el puerto 5000.
2. Las rutas delegan en el controlador, que usa el modelo SQLAlchemy.
3. La API responde en JSON.
4. React dibuja las tarjetas de producto.

</details>

<a href="https://github.com/Andres3105/Api-Rest-Laravel-Docker">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/proj3-es-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/proj3-es-light.svg">
  <img width="100%" src="assets/proj3-es-dark.svg" alt="API REST con Laravel y Docker">
</picture>
</a>

<details>
<summary>¿Cómo funciona?</summary>

1. Docker Compose levanta tres servicios: app, MySQL y phpMyAdmin.
2. La app Laravel (Apache) expone `/api/v1/products` en el puerto 8080.
3. `ProductController` usa Eloquent contra MySQL y responde en JSON.
4. phpMyAdmin (puerto 8081) permite revisar la base de datos.

</details>

<a href="https://github.com/Andres3105/Sistema-Generacion-Tokens-Acceso">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/proj4-es-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/proj4-es-light.svg">
  <img width="100%" src="assets/proj4-es-dark.svg" alt="Sistema de acceso con tokens">
</picture>
</a>

<details>
<summary>¿Cómo funciona?</summary>

1. Para recuperar la clave se verifican correo, nombre y dirección.
2. Se genera un token de 10 caracteres y se guarda en `localStorage`.
3. El usuario ingresa correo y token.
4. Define la nueva contraseña y el token se elimina.

</details>

<a href="https://github.com/Andres3105/Proyectos-JS">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/proj5-es-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/proj5-es-light.svg">
  <img width="100%" src="assets/proj5-es-dark.svg" alt="Catálogo de mini proyectos en JavaScript">
</picture>
</a>

<details>
<summary>¿Cómo funciona?</summary>

1. Cada mini app vive en su propia carpeta.
2. Cada una tiene su `index.html`, hoja de estilos y script.
3. No usan frameworks: se abren directo en el navegador.

</details>

[Ver todos mis repositorios en GitHub](https://github.com/Andres3105?tab=repositories) · [Ver mi portafolio](https://andres3105.github.io/)

<br>

### Educación

| Período | Institución | Título |
|:---|:---|:---|
| En curso · Octavo semestre | Corporación Universitaria Minuto de Dios | Ingeniería de Sistemas |
| 2024 | SENA | Tecnólogo en Análisis y Desarrollo de Software |
| 2022 | SENA | Técnico en Programación de Software |

<details>
<summary>Formación complementaria</summary>

| Curso | Institución | Año |
|:---|:---|:---:|
| Microsoft Excel 2016 | SENA | 2023 |
| Microsoft PowerPoint 2010 | SENA | 2023 |
| Servicios Microsoft 365 | SENA | 2022 |

</details>

<br>

<a name="contacto"></a>

### Contacto

Disponible para nuevas oportunidades como desarrollador. Escríbeme o revisa mi código.

[Correo](mailto:andresbohorquezc05@gmail.com) · [LinkedIn](https://www.linkedin.com/in/andresbohorquez5) · [GitHub](https://github.com/Andres3105) · [Hoja de vida](https://andres3105.github.io/cv/CV_Andres_Bohorquez_Es.pdf)

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-es-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/footer-es-light.svg">
  <img width="100%" src="assets/footer-es-dark.svg" alt="Gracias por visitar mi perfil">
</picture>
