from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def pic(name,lang,alt):
    return f'''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-{lang}-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/{name}-{lang}-light.svg">
  <img width="100%" src="assets/{name}-{lang}-dark.svg" alt="{alt}">
</picture>'''

ES='''## 01 · Sobre mí

Tecnólogo en Análisis y Desarrollo de Software e Ingeniero de Sistemas en formación. Desarrollo soluciones backend con **C# y .NET**, integraciones con **APIs REST y RabbitMQ**, procedimientos almacenados en **SQL Server** y automatización de despliegues con **PowerShell**. También tengo experiencia en automatización de pruebas y gobierno de datos. Aprendo rápido, trabajo en equipo y comunico con claridad.

> *La disciplina y la constancia superan al talento.*

{terminal}

## 02 · Tecnologías

{stack}

**Lenguajes:** C#, Java, JavaScript, HTML, CSS.
**Frameworks:** .NET, Angular.
**Bases de datos:** SQL Server, MySQL.
**Integración:** APIs REST, RabbitMQ, PowerShell.
**Testing y automatización:** Selenium WebDriver, Azure DevOps, n8n.
**Herramientas:** Git, GitHub, Visual Studio, Excel.
**Proyectos personales:** Python (Flask), PHP (Laravel), React, Docker.
**Metodologías:** Scrum, casos de prueba, trazabilidad.

## 03 · Facturación electrónica e integración

{pipeline}

Construí desde cero el XML de factura electrónica bajo **UBL 2.1** y los requisitos de la **DIAN**, con mapeo de DTO y validación de XML y JSON. Los workers procesan de forma asíncrona, consultan estados, manejan excepciones y reintentan; los datos salen de procedimientos almacenados de SQL Server. El diagrama es una representación conceptual, no documentación interna de la empresa.

## 04 · Experiencia profesional

### Sistran Colombia S.A. · Analista Programador
**Abr 2026 — Nov 2026**

- Participé en la adaptación del componente de facturación electrónica de SBS Seguros, integrando a Estupendo con C#, .NET Framework y .NET 8.
- Desarrollé y adapté librerías y workers con APIs REST y RabbitMQ; escribí procedimientos almacenados y scripts T-SQL para extracción y validación según cada modalidad de facturación.
- Creé herramientas PowerShell para instalar, configurar y desinstalar aplicaciones, servicios Windows y sitios en IIS.
- Realicé pruebas de integración, depuración con logs y control de cambios con Git y Azure DevOps.

`C#` · `.NET 8` · `RabbitMQ` · `SQL Server` · `PowerShell` · `UBL 2.1` · `Azure DevOps`

### Sistran Colombia S.A. · Estudiante de Programación
**Nov 2024 — Oct 2025**

- Desarrollo con enfoque en APIs REST y automatizaciones en n8n; gestión de ramas, merges y pull requests en Git.
- Automaticé pruebas en C# integradas con Azure DevOps, ejecución iterativa de casos y reportes automáticos; pruebas con Selenium WebDriver en Visual Studio.
- Documenté casos de prueba, historias de usuario, tareas y bugs en Azure DevOps.

`C#` · `Selenium` · `Azure DevOps` · `n8n` · `Git`

### Banco Popular S.A. · Practicante Gobierno de Datos
**Dic 2023 — Jun 2024**

- Actualicé archivos de referencia y mantuve la calidad de datos según las reglas establecidas.
- Apoyé la actualización del modelo de gobierno de información, preparé informes de calidad con tableros y colaboré en pruebas de datos críticos con líderes de dominio.

`Calidad de datos` · `Gobierno de datos` · `Tableros` · `Excel`

## 05 · Proyectos destacados

Una selección de mis repositorios públicos en GitHub.

### Una tienda, dos arquitecturas

El mismo CRUD de productos construido dos veces: primero como app Flask con sus propias vistas y luego como frontend React separado de una API REST.

**[Tienda tecnológica con Flask y Jinja2](https://github.com/Andres3105/Tienda_Tecnologia_Monolitica)** · *Monolito* · Mar 2026
Una sola app Flask con plantillas Jinja2: CRUD, carga de imágenes, control dinámico de stock e interfaz responsive con Bootstrap 5.
`Flask` · `Jinja2` · `Bootstrap 5` · `SQLite`

**[Tienda tecnológica con React y Flask](https://github.com/Andres3105/Tienda_Tecnologia_Microservicios)** · *Frontend y API separados* · Mar 2026
Frontend React y API REST en Flask comunicados por HTTP, con carga de imágenes y arquitectura por capas (modelos, controladores, rutas).
`React` · `Flask` · `SQLAlchemy` · `SQLite` · `REST` · `Bootstrap`

### Otros proyectos

**[API REST con Laravel y Docker](https://github.com/Andres3105/Api-Rest-Laravel-Docker)** · Abr 2026
API REST (v1) para el CRUD de productos con Laravel y MySQL, orquestada con Docker Compose junto a phpMyAdmin, con red interna aislada y datos persistentes.
`Laravel` · `PHP` · `MySQL` · `Docker Compose` · `Apache`

**[Sistema de acceso con tokens](https://github.com/Andres3105/Sistema-Generacion-Tokens-Acceso)** · Oct 2023
Inicio de sesión con tokens, recuperación de contraseña y gestión de usuarios, con Web Components (Lit) y Vite.
`Lit` · `Web Components` · `JavaScript` · `Vite`

**[Catálogo de mini proyectos en JavaScript](https://github.com/Andres3105/Proyectos-JS)** · Nov 2023
14 aplicaciones pequeñas en HTML, CSS y JavaScript puro: calculadora, relojes analógico y digital, cronómetro, menús, cuenta regresiva de Navidad y más.
`HTML` · `CSS` · `JavaScript`

[Ver todos mis repositorios en GitHub](https://github.com/Andres3105?tab=repositories) · [Ver mi portafolio](https://andres3105.github.io/)

## 06 · Actividad en GitHub

{overview}

{languages}

{contributions}

<details>
<summary>Ver recorridos animados y mapa en relieve</summary>

{snake}

{isometric}

</details>

*Datos generados con GitHub Actions. Las contribuciones reflejan los datos accesibles al token de la automatización; los lenguajes se calculan por bytes de código de repositorios públicos propios, excluyendo forks.*

## 07 · Educación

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

## 08 · Contacto

Disponible para nuevas oportunidades como desarrollador. Escríbeme o revisa mi código.

[Correo](mailto:andresbohorquezc05@gmail.com) · [LinkedIn](https://www.linkedin.com/in/andresbohorquez5) · [GitHub](https://github.com/Andres3105) · [Hoja de vida](https://andres3105.github.io/cv/CV_Andres_Bohorquez_Es.pdf)
'''
EN='''## 01 · About me

Software Analysis and Development Technologist and Systems Engineering student. I develop backend solutions with **C# and .NET**, integrations using **REST APIs and RabbitMQ**, **SQL Server** stored procedures and deployment automation using **PowerShell**. I also have experience in test automation and data governance. I learn quickly, work collaboratively and communicate clearly.

> *Discipline and consistency surpass talent.*

{terminal}

## 02 · Technologies

{stack}

**Languages:** C#, Java, JavaScript, HTML, CSS.
**Frameworks:** .NET, Angular.
**Databases:** SQL Server, MySQL.
**Integration:** REST APIs, RabbitMQ, PowerShell.
**Testing and automation:** Selenium WebDriver, Azure DevOps, n8n.
**Tools:** Git, GitHub, Visual Studio, Excel.
**Personal projects:** Python (Flask), PHP (Laravel), React, Docker.
**Methodologies:** Scrum, test cases, traceability.

## 03 · Electronic invoicing and integration

{pipeline}

I built electronic invoice XML from scratch under **UBL 2.1** and Colombian **DIAN** requirements, including DTO mapping and XML and JSON validation. Workers process asynchronously, query statuses, handle exceptions and retry; data comes from SQL Server stored procedures. This is a conceptual diagram, not internal company documentation.

## 04 · Professional experience

### Sistran Colombia S.A. · Programmer Analyst
**Apr 2026 — Nov 2026**

- Helped adapt SBS Seguros' electronic invoicing component, integrating Estupendo with C#, .NET Framework and .NET 8.
- Developed and adapted libraries and workers using REST APIs and RabbitMQ; wrote stored procedures and T-SQL scripts to extract and validate data for each invoicing modality.
- Created PowerShell tools to install, configure and uninstall applications, Windows services and IIS sites.
- Performed integration tests, log-based debugging and change control with Git and Azure DevOps.

`C#` · `.NET 8` · `RabbitMQ` · `SQL Server` · `PowerShell` · `UBL 2.1` · `Azure DevOps`

### Sistran Colombia S.A. · Programming Student
**Nov 2024 — Oct 2025**

- Developed software focused on REST APIs and n8n automation; managed Git branches, merges and pull requests.
- Automated C# tests integrated with Azure DevOps, iterative test case execution and automated reports; performed Selenium WebDriver tests in Visual Studio.
- Documented test cases, user stories, tasks and bugs in Azure DevOps.

`C#` · `Selenium` · `Azure DevOps` · `n8n` · `Git`

### Banco Popular S.A. · Data Governance Intern
**Dec 2023 — Jun 2024**

- Updated reference data files and maintained data quality according to established rules.
- Supported the information governance model update, prepared data quality reports with dashboards and collaborated on critical data quality tests with domain leads.

`Data quality` · `Data governance` · `Dashboards` · `Excel`

## 05 · Featured projects

A selection of my public GitHub repositories.

### One store, two architectures

The same product CRUD built twice: first as a Flask app with its own views, then as a React frontend separated from a REST API.

**[Tech store with Flask and Jinja2](https://github.com/Andres3105/Tienda_Tecnologia_Monolitica)** · *Monolith* · Mar 2026
A single Flask app with Jinja2 templates: CRUD, image upload, dynamic stock control and a responsive Bootstrap 5 interface.
`Flask` · `Jinja2` · `Bootstrap 5` · `SQLite`

**[Tech store with React and Flask](https://github.com/Andres3105/Tienda_Tecnologia_Microservicios)** · *Separated frontend and API* · Mar 2026
React frontend and Flask REST API communicating over HTTP, with image upload and a layered architecture (models, controllers, routes).
`React` · `Flask` · `SQLAlchemy` · `SQLite` · `REST` · `Bootstrap`

### Other projects

**[REST API with Laravel and Docker](https://github.com/Andres3105/Api-Rest-Laravel-Docker)** · Apr 2026
Product CRUD REST API (v1) built with Laravel and MySQL, orchestrated with Docker Compose alongside phpMyAdmin, with an isolated internal network and persistent data.
`Laravel` · `PHP` · `MySQL` · `Docker Compose` · `Apache`

**[Token-based access system](https://github.com/Andres3105/Sistema-Generacion-Tokens-Acceso)** · Oct 2023
Token login, password recovery and user management, built with Web Components (Lit) and Vite.
`Lit` · `Web Components` · `JavaScript` · `Vite`

**[JavaScript mini projects catalog](https://github.com/Andres3105/Proyectos-JS)** · Nov 2023
14 small apps in plain HTML, CSS and JavaScript: calculator, analog and digital clocks, stopwatch, menus, a Christmas countdown and more.
`HTML` · `CSS` · `JavaScript`

[See all my repositories on GitHub](https://github.com/Andres3105?tab=repositories) · [Visit my portfolio](https://andres3105.github.io/)

## 06 · GitHub activity

{overview}

{languages}

{contributions}

<details>
<summary>Animated contribution trail and relief map</summary>

{snake}

{isometric}

</details>

*Generated by GitHub Actions. Contributions reflect data accessible to the automation token; languages are calculated from code bytes in owned public repositories, excluding forks.*

## 07 · Education

| Period | Institution | Qualification |
|:---|:---|:---|
| In progress · Eighth semester | Corporación Universitaria Minuto de Dios | Systems Engineering |
| 2024 | SENA | Software Analysis and Development Technologist |
| 2022 | SENA | Software Programming Technician |

<details>
<summary>Additional training</summary>

| Course | Institution | Year |
|:---|:---|:---:|
| Microsoft Excel 2016 | SENA | 2023 |
| Microsoft PowerPoint 2010 | SENA | 2023 |
| Microsoft 365 Services | SENA | 2022 |

</details>

## 08 · Contact

Available for new developer opportunities. Get in touch or take a look at my code.

[Email](mailto:andresbohorquezc05@gmail.com) · [LinkedIn](https://www.linkedin.com/in/andresbohorquez5) · [GitHub](https://github.com/Andres3105) · [Résumé](https://andres3105.github.io/cv/CV_Andres_Bohorquez_En.pdf)
'''
for lang,body in [('es',ES),('en',EN)]:
    es=lang=='es'
    names=['terminal','stack','pipeline','overview','languages','contributions','snake','isometric']
    alts=['Terminal de perfil','Tecnologías agrupadas','Diagrama conceptual de facturación electrónica','Estadísticas de GitHub','Lenguajes de repositorios','Calendario de contribuciones','Recorrido animado','Mapa en relieve'] if es else ['Profile terminal','Technology groups','Conceptual invoicing flow','GitHub statistics','Repository languages','Contribution calendar','Animated contribution trail','Contribution relief']
    cards={name:pic(name,lang,alt) for name,alt in zip(names,alts)}
    header=pic('header',lang,'Andrés Bohórquez · Backend Developer')
    nav='**Español** · [English](README.en.md)' if es else '[Español](README.md) · **English**'
    links='[Portafolio](https://andres3105.github.io/) · [GitHub](https://github.com/Andres3105) · Bogotá, Colombia' if es else '[Portfolio](https://andres3105.github.io/) · [GitHub](https://github.com/Andres3105) · Bogotá, Colombia'
    out=f'<!-- Profile 2.0 · self-contained SVGs · scripts/build_readme.py -->\n\n<div align="center">\n\n{header}\n\n{nav}\n\n{links}\n\n</div>\n\n'+body.format(**cards)+'\n---\n\n'+pic('footer',lang,'Gracias por visitar mi perfil' if es else 'Thanks for visiting my profile')+'\n'
    (ROOT/('README.md' if es else 'README.en.md')).write_text(out,encoding='utf-8')
