<!-- Profile 5.0 · self-contained SVGs · scripts/build_readme.py -->

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-en-light.svg">
  <img width="100%" src="assets/header-en-dark.svg" alt="Andrés Bohórquez · Backend Developer">
</picture>

<a href="#stack"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav1-en-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/nav1-en-light.svg"><img width="23%" src="assets/nav1-en-dark.svg" alt="Stack"></picture></a>
<a href="#experiencia"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav2-en-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/nav2-en-light.svg"><img width="23%" src="assets/nav2-en-dark.svg" alt="Experience"></picture></a>
<a href="#proyectos"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav3-en-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/nav3-en-light.svg"><img width="23%" src="assets/nav3-en-dark.svg" alt="Projects"></picture></a>
<a href="#contacto"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/nav4-en-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/nav4-en-light.svg"><img width="23%" src="assets/nav4-en-dark.svg" alt="Contact"></picture></a>

[Español](README.md) · **English**

[Portfolio](https://andres3105.github.io/) · [GitHub](https://github.com/Andres3105) · Bogotá, Colombia

</div>

### About

Software Analysis and Development Technologist and Systems Engineering student. I develop backend solutions with **C# and .NET**, integrations using **REST APIs and RabbitMQ**, **SQL Server** stored procedures and deployment automation using **PowerShell**. I also have experience in test automation and data governance. I learn quickly, work collaboratively and communicate clearly.

> *Discipline and consistency surpass talent.*

<br>

<a name="stack"></a>

### Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stack-en-light.svg">
  <img width="100%" src="assets/stack-en-dark.svg" alt="Technology groups">
</picture>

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

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/pipeline-en-light.svg">
  <img width="100%" src="assets/pipeline-en-dark.svg" alt="Conceptual invoicing flow">
</picture>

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

<a href="https://github.com/Andres3105/Tienda_Tecnologia_Monolitica">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/proj1-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/proj1-en-light.svg">
  <img width="100%" src="assets/proj1-en-dark.svg" alt="Tech store with Flask and Jinja2 (monolith)">
</picture>
</a>

<details>
<summary>How does it work?</summary>

1. The browser requests `/productos` from the Flask app.
2. `ProductoDAO` queries SQLite and builds `ProductoDTO` objects.
3. Jinja2 renders the HTML on the server and returns it.
4. Create, edit and delete use routes in the same app.

</details>

<a href="https://github.com/Andres3105/Tienda_Tecnologia_Microservicios">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/proj2-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/proj2-en-light.svg">
  <img width="100%" src="assets/proj2-en-dark.svg" alt="Tech store with React and Flask">
</picture>
</a>

<details>
<summary>How does it work?</summary>

1. React (axios) calls the Flask API on port 5000.
2. Routes delegate to the controller, which uses the SQLAlchemy model.
3. The API responds with JSON.
4. React renders the product cards.

</details>

<a href="https://github.com/Andres3105/Api-Rest-Laravel-Docker">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/proj3-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/proj3-en-light.svg">
  <img width="100%" src="assets/proj3-en-dark.svg" alt="REST API with Laravel and Docker">
</picture>
</a>

<details>
<summary>How does it work?</summary>

1. Docker Compose starts three services: app, MySQL and phpMyAdmin.
2. The Laravel app (Apache) exposes `/api/v1/products` on port 8080.
3. `ProductController` uses Eloquent against MySQL and responds with JSON.
4. phpMyAdmin (port 8081) lets you inspect the database.

</details>

<a href="https://github.com/Andres3105/Sistema-Generacion-Tokens-Acceso">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/proj4-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/proj4-en-light.svg">
  <img width="100%" src="assets/proj4-en-dark.svg" alt="Token-based access system">
</picture>
</a>

<details>
<summary>How does it work?</summary>

1. To recover the password, email, name and address are verified.
2. A 10-character token is generated and stored in `localStorage`.
3. The user enters email and token.
4. A new password is set and the token is deleted.

</details>

<a href="https://github.com/Andres3105/Proyectos-JS">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/proj5-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/proj5-en-light.svg">
  <img width="100%" src="assets/proj5-en-dark.svg" alt="JavaScript mini projects catalog">
</picture>
</a>

<details>
<summary>How does it work?</summary>

1. Each mini app lives in its own folder.
2. Each has its own `index.html`, stylesheet and script.
3. No frameworks: they open directly in the browser.

</details>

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

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-en-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/footer-en-light.svg">
  <img width="100%" src="assets/footer-en-dark.svg" alt="Thanks for visiting my profile">
</picture>
