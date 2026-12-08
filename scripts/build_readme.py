from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

REPOS={'proj1':'Tienda_Tecnologia_Monolitica','proj2':'Tienda_Tecnologia_Microservicios','proj3':'Api-Rest-Laravel-Docker','proj4':'Sistema-Generacion-Tokens-Acceso','proj5':'Proyectos-JS'}

def pic(name,lang,alt):
    if name in REPOS:
        return f'<a href="https://github.com/Andres3105/{REPOS[name]}">\n'+_pic(name,lang,alt)+'\n</a>'
    return _pic(name,lang,alt)

def _pic(name,lang,alt):
    return f'''<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-{lang}-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/{name}-{lang}-light.svg">
  <img width="100%" src="assets/{name}-{lang}-dark.svg" alt="{alt}">
</picture>'''

HOW={
 'proj1':(['El navegador pide `/productos` a la app Flask.','`ProductoDAO` consulta SQLite y arma objetos `ProductoDTO`.','Jinja2 genera el HTML en el servidor y lo devuelve.','Crear, editar y eliminar usan rutas de la misma app.'],
          ['The browser requests `/productos` from the Flask app.','`ProductoDAO` queries SQLite and builds `ProductoDTO` objects.','Jinja2 renders the HTML on the server and returns it.','Create, edit and delete use routes in the same app.']),
 'proj2':(['React (axios) llama a la API Flask en el puerto 5000.','Las rutas delegan en el controlador, que usa el modelo SQLAlchemy.','La API responde en JSON.','React dibuja las tarjetas de producto.'],
          ['React (axios) calls the Flask API on port 5000.','Routes delegate to the controller, which uses the SQLAlchemy model.','The API responds with JSON.','React renders the product cards.']),
 'proj3':(['Docker Compose levanta tres servicios: app, MySQL y phpMyAdmin.','La app Laravel (Apache) expone `/api/v1/products` en el puerto 8080.','`ProductController` usa Eloquent contra MySQL y responde en JSON.','phpMyAdmin (puerto 8081) permite revisar la base de datos.'],
          ['Docker Compose starts three services: app, MySQL and phpMyAdmin.','The Laravel app (Apache) exposes `/api/v1/products` on port 8080.','`ProductController` uses Eloquent against MySQL and responds with JSON.','phpMyAdmin (port 8081) lets you inspect the database.']),
 'proj4':(['Para recuperar la clave se verifican correo, nombre y dirección.','Se genera un token de 10 caracteres y se guarda en `localStorage`.','El usuario ingresa correo y token.','Define la nueva contraseña y el token se elimina.'],
          ['To recover the password, email, name and address are verified.','A 10-character token is generated and stored in `localStorage`.','The user enters email and token.','A new password is set and the token is deleted.']),
 'proj5':(['Cada mini app vive en su propia carpeta.','Cada una tiene su `index.html`, hoja de estilos y script.','No usan frameworks: se abren directo en el navegador.'],
          ['Each mini app lives in its own folder.','Each has its own `index.html`, stylesheet and script.','No frameworks: they open directly in the browser.']),
}
def how(name,es):
    steps='\n'.join(f'{i}. {s}' for i,s in enumerate(HOW[name][0 if es else 1],1))
    return f'<details>\n<summary>{"¿Cómo funciona?" if es else "How does it work?"}</summary>\n\n{steps}\n\n</details>'
def button(i,anchor,lang,alt):
    n=f'nav{i}'
    return f'<a href="#{anchor}"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/{n}-{lang}-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/{n}-{lang}-light.svg"><img width="23%" src="assets/{n}-{lang}-dark.svg" alt="{alt}"></picture></a>'
ES='''### Sobre mí

Tecnólogo en Análisis y Desarrollo de Software e Ingeniero de Sistemas en formación. Desarrollo soluciones backend con **C# y .NET**, integraciones con **APIs REST y RabbitMQ**, procedimientos almacenados en **SQL Server** y automatización de despliegues con **PowerShell**. También tengo experiencia en automatización de pruebas y gobierno de datos. Aprendo rápido, trabajo en equipo y comunico con claridad.

> *La disciplina y la constancia superan al talento.*

<br>

<a name="stack"></a>

### Stack

{stack}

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

{pipeline}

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

{proj1}

{proj2}

{proj3}

{proj4}

{proj5}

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
'''
EN='''### About

Software Analysis and Development Technologist and Systems Engineering student. I develop backend solutions with **C# and .NET**, integrations using **REST APIs and RabbitMQ**, **SQL Server** stored procedures and deployment automation using **PowerShell**. I also have experience in test automation and data governance. I learn quickly, work collaboratively and communicate clearly.

> *Discipline and consistency surpass talent.*

<br>

<a name="stack"></a>

### Stack

{stack}

<details>
<summary>See details</summary>

- **Languages:** C#, Java, JavaScript, HTML, CSS.
- **Frameworks:** .NET, Angular.
- **Databases:** SQL Server, MySQL.
- **Integration:** REST APIs, RabbitMQ, PowerShell.
- **Testing and automation:** Selenium WebDriver, Azure DevOps, n8n.
- **Tools:** Git, GitHub, Visual Studio, Excel.
- **Personal projects:** Python (Flask), PHP (Laravel), React, Docker.
- **Methodologies:** Scrum, test cases, traceability.

</details>

<br>

<a name="experiencia"></a>

### Experience

#### Sistran Colombia S.A. · Programmer Analyst
**Apr 2026 — Nov 2026**

- Helped adapt SBS Seguros' electronic invoicing component, integrating Estupendo with C#, .NET Framework and .NET 8.
- Developed and adapted libraries and workers using REST APIs and RabbitMQ; wrote stored procedures and T-SQL scripts to extract and validate data for each invoicing modality.
- Created PowerShell tools to install, configure and uninstall applications, Windows services and IIS sites.
- Performed integration tests, log-based debugging and change control with Git and Azure DevOps.

`C#` · `.NET 8` · `RabbitMQ` · `SQL Server` · `PowerShell` · `UBL 2.1` · `Azure DevOps`

{pipeline}

I built electronic invoice XML from scratch under **UBL 2.1** and Colombian **DIAN** requirements, including DTO mapping and XML and JSON validation. Workers process asynchronously, query statuses, handle exceptions and retry; data comes from SQL Server stored procedures. This is a conceptual diagram, not internal company documentation.

<details>
<summary>Earlier experience</summary>

#### Sistran Colombia S.A. · Programming Student
**Nov 2024 — Oct 2025**

- Developed software focused on REST APIs and n8n automation; managed Git branches, merges and pull requests.
- Automated C# tests integrated with Azure DevOps, iterative test case execution and automated reports; performed Selenium WebDriver tests in Visual Studio.
- Documented test cases, user stories, tasks and bugs in Azure DevOps.

`C#` · `Selenium` · `Azure DevOps` · `n8n` · `Git`

#### Banco Popular S.A. · Data Governance Intern
**Dec 2023 — Jun 2024**

- Updated reference data files and maintained data quality according to established rules.
- Supported the information governance model update, prepared data quality reports with dashboards and collaborated on critical data quality tests with domain leads.

`Data quality` · `Data governance` · `Dashboards` · `Excel`

</details>

<br>

<a name="proyectos"></a>

### Projects

A selection of my public GitHub repositories. Each card links to its repository.

The same product CRUD built twice: first as a Flask app with its own views, then as a React frontend separated from a REST API.

{proj1}

{proj2}

{proj3}

{proj4}

{proj5}

[See all my repositories on GitHub](https://github.com/Andres3105?tab=repositories) · [Visit my portfolio](https://andres3105.github.io/)

<br>

### Education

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

<br>

<a name="contacto"></a>

### Contact

Available for new developer opportunities. Get in touch or take a look at my code.

[Email](mailto:andresbohorquezc05@gmail.com) · [LinkedIn](https://www.linkedin.com/in/andresbohorquez5) · [GitHub](https://github.com/Andres3105) · [Résumé](https://andres3105.github.io/cv/CV_Andres_Bohorquez_En.pdf)
'''
for lang,body in [('es',ES),('en',EN)]:
    es=lang=='es'
    names=['stack','pipeline','proj1','proj2','proj3','proj4','proj5']
    alts=['Tecnologías agrupadas','Diagrama conceptual de facturación electrónica','Tienda tecnológica con Flask y Jinja2 (monolito)','Tienda tecnológica con React y Flask','API REST con Laravel y Docker','Sistema de acceso con tokens','Catálogo de mini proyectos en JavaScript'] if es else ['Technology groups','Conceptual invoicing flow','Tech store with Flask and Jinja2 (monolith)','Tech store with React and Flask','REST API with Laravel and Docker','Token-based access system','JavaScript mini projects catalog']
    cards={name:pic(name,lang,alt) for name,alt in zip(names,alts)}
    for k in HOW: cards[k]+='\n\n'+how(k,es)
    labels=['Stack','Experiencia','Proyectos','Contacto'] if es else ['Stack','Experience','Projects','Contact']
    menu='\n'.join(button(i,a,lang,l) for i,(a,l) in enumerate(zip(['stack','experiencia','proyectos','contacto'],labels),1))
    header=pic('header',lang,'Andrés Bohórquez · Backend Developer')
    nav='**Español** · [English](README.en.md)' if es else '[Español](README.md) · **English**'
    links='[Portafolio](https://andres3105.github.io/) · [GitHub](https://github.com/Andres3105) · Bogotá, Colombia' if es else '[Portfolio](https://andres3105.github.io/) · [GitHub](https://github.com/Andres3105) · Bogotá, Colombia'
    out=f'<!-- Profile 5.0 · self-contained SVGs · scripts/build_readme.py -->\n\n<div align="center">\n\n{header}\n\n{menu}\n\n{nav}\n\n{links}\n\n</div>\n\n'+body.format(**cards)+'\n---\n\n'+pic('footer',lang,'Gracias por visitar mi perfil' if es else 'Thanks for visiting my profile')+'\n'
    (ROOT/('README.md' if es else 'README.en.md')).write_text(out,encoding='utf-8')
