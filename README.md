<!-- ═══════════════ HEADER ═══════════════ -->
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,100:334155&height=200&section=header&text=Azizbek%20Baxtiyorov&fontSize=42&fontColor=FFFFFF&fontAlignY=38&desc=Full-Stack%20Developer%20%7C%20Applied%20AI%20%26%20Automation&descAlignY=60&descSize=16" alt="Azizbek Baxtiyorov banner" width="100%" />

<a href="https://github.com/Azizbek0770">
  <img src="https://github.com/Azizbek0770.png?size=200" width="130" alt="Azizbek Baxtiyorov" style="border-radius:50%;" />
</a>

<a href="https://github.com/Azizbek0770">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=20&pause=1400&color=38BDF8&center=true&vCenter=true&width=720&height=40&lines=Building+intelligent+software+for+real+business+problems;RAG+%26+LLM+applications+with+grounded+answers;Full-stack+systems+with+real-time+features;BSc+Computer+Science+%40+TSI%2C+Riga" alt="Typing animation" />
</a>

<br/>

![Location](https://img.shields.io/badge/Riga%2C_Latvia-334155?style=for-the-badge&logo=googlemaps&logoColor=white)
![Education](https://img.shields.io/badge/BSc_Computer_Science-334155?style=for-the-badge&logo=academia&logoColor=white)
![Availability](https://img.shields.io/badge/Open_to_Work-15803D?style=for-the-badge)

<br/>

**[Projects](#featured-projects)** &nbsp;·&nbsp; **[Tech Stack](#tech-stack)** &nbsp;·&nbsp; **[Education](#education)** &nbsp;·&nbsp; **[Contact](#lets-connect)**

</div>

---

## About Me

I'm a Computer Science student at the **Transport and Telecommunication Institute (TSI)** in Riga, building full-stack products, AI-powered applications, and business automation systems.

I like turning messy, real-world requirements into software that is **clear, maintainable, and useful**. My work sits where software engineering, applied AI, and practical business needs meet.

```yaml
focus:       Full-stack development · Applied AI · Automation
exploring:   Retrieval-Augmented Generation (RAG), LLM integration
working_with: REST APIs, relational databases, real-time systems
strengthening: Algorithms, computer architecture, software design
looking_for: Junior developer roles · Internships · Collaborative projects
```

---

## Featured Projects

<table>
<tr>
<td width="50%" valign="top">

### WARETRACE
**Industrial Warehouse Intelligence**

A full-stack prototype that combines inventory management, a 3D digital twin, simulated autonomous robot (AMR) operations, and AI-assisted knowledge retrieval.

- Interactive 3D warehouse digital twin
- Real-time updates over WebSockets
- Simulated AMR mission control
- Grounded RAG for operational knowledge
- Domain and backend integration tests

![React](https://img.shields.io/badge/React-334155?style=flat-square&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-334155?style=flat-square&logo=typescript&logoColor=61A9FF)
![Three.js](https://img.shields.io/badge/Three.js-334155?style=flat-square&logo=threedotjs&logoColor=white)
![Django](https://img.shields.io/badge/Django-334155?style=flat-square&logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-334155?style=flat-square&logo=postgresql&logoColor=81A9E0)

[**View Repository →**](https://github.com/Azizbek0770/WareTracePrototype)

</td>
<td width="50%" valign="top">

### FinRAG
**Financial Document Intelligence**

A multilingual RAG platform built for the **NBU RAG Challenge at UzHack 2026**, answering financial questions with source-backed results.

- Financial document ingestion and parsing
- Hybrid semantic + keyword retrieval
- PDF, Excel, and JSON processing
- Source-backed question answering
- Uzbek and Russian language support

![Python](https://img.shields.io/badge/Python-334155?style=flat-square&logo=python&logoColor=FFD43B)
![FastAPI](https://img.shields.io/badge/FastAPI-334155?style=flat-square&logo=fastapi&logoColor=00D1B2)
![React](https://img.shields.io/badge/React-334155?style=flat-square&logo=react&logoColor=61DAFB)
![FAISS](https://img.shields.io/badge/FAISS-334155?style=flat-square)
![LangChain](https://img.shields.io/badge/LangChain-334155?style=flat-square&logo=langchain&logoColor=white)

[**View Repository →**](https://github.com/Azizbek0770/UzHack-Hackaton)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Ikrom Restaurant
**Food Ordering & Delivery Platform**

A multi-role restaurant ecosystem that connects Telegram Mini Apps, delivery operations, payments, and admin tooling.

- Customer and delivery partner apps
- Role-based authentication and authorization
- Admin dashboard and order management
- Real-time order updates
- Payment gateway integration and dev simulation

![React](https://img.shields.io/badge/React-334155?style=flat-square&logo=react&logoColor=61DAFB)
![Node.js](https://img.shields.io/badge/Node.js-334155?style=flat-square&logo=nodedotjs&logoColor=83CD29)
![Socket.IO](https://img.shields.io/badge/Socket.IO-334155?style=flat-square&logo=socketdotio&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-334155?style=flat-square&logo=postgresql&logoColor=81A9E0)
![Docker](https://img.shields.io/badge/Docker-334155?style=flat-square&logo=docker&logoColor=2496ED)

[**View Repository →**](https://github.com/Azizbek0770/Ikrom-Restaurant)

</td>
<td width="50%" valign="top">

### ProfessionalCRM
**Client Relationship Management**

A lightweight business management app for freelancers, consultants, and independent professionals.

- Contact and client management
- Visual sales pipeline
- Follow-up scheduling
- Analytics dashboard
- Responsive interface

![React](https://img.shields.io/badge/React-334155?style=flat-square&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-334155?style=flat-square&logo=typescript&logoColor=61A9FF)
![Express](https://img.shields.io/badge/Express.js-334155?style=flat-square&logo=express&logoColor=white)

[**View Repository →**](https://github.com/Azizbek0770/ProfessionalCRM)

</td>
</tr>
</table>

### How the AI projects work

<details>
<summary><b>FinRAG — retrieval pipeline</b></summary>

```mermaid
flowchart LR
    A[PDF / Excel / JSON] --> B[Parse & Chunk]
    B --> C[(FAISS Vector Index)]
    B --> D[(Keyword Index)]
    Q[User Question<br/>UZ / RU] --> E{Hybrid Retrieval}
    C --> E
    D --> E
    E --> F[LLM via LangChain]
    F --> G[Answer + Sources]
```

</details>

<details>
<summary><b>WARETRACE — system overview</b></summary>

```mermaid
flowchart LR
    UI[React + TypeScript<br/>Three.js Digital Twin] <-->|WebSockets| API[Django Backend]
    API <--> DB[(PostgreSQL)]
    API --> SIM[Simulated AMR<br/>Mission Control]
    API --> RAG[Grounded RAG<br/>Operational Knowledge]
```

</details>

---

## Tech Stack

<table>
<tr>
<td><b>Languages</b></td>
<td>
  <img src="https://skillicons.dev/icons?i=js,ts,py,cpp,postgres&perline=10" alt="Languages" />
</td>
</tr>
<tr>
<td><b>Frontend</b></td>
<td>
  <img src="https://skillicons.dev/icons?i=react,nextjs,html,css,tailwind,vite,threejs&perline=10" alt="Frontend" />
</td>
</tr>
<tr>
<td><b>Backend</b></td>
<td>
  <img src="https://skillicons.dev/icons?i=nodejs,express,django,fastapi&perline=10" alt="Backend" />
</td>
</tr>
<tr>
<td><b>Data & Infra</b></td>
<td>
  <img src="https://skillicons.dev/icons?i=postgres,supabase,sqlite,docker,nginx,git,linux&perline=10" alt="Databases and infrastructure" />
</td>
</tr>
<tr>
<td><b>Applied AI</b></td>
<td>

![RAG](https://img.shields.io/badge/RAG-334155?style=flat-square)
![LLM Integration](https://img.shields.io/badge/LLM_Integration-334155?style=flat-square)
![LangChain](https://img.shields.io/badge/LangChain-334155?style=flat-square&logo=langchain&logoColor=white)
![FAISS](https://img.shields.io/badge/FAISS-334155?style=flat-square)
![Pandas](https://img.shields.io/badge/Pandas-334155?style=flat-square&logo=pandas&logoColor=white)
![Workflow Automation](https://img.shields.io/badge/Workflow_Automation-334155?style=flat-square)

</td>
</tr>
</table>

---

## Engineering Focus

| Domain | What I care about |
| :--- | :--- |
| **Software Engineering** | Modular architecture, maintainability, testing |
| **Backend Systems** | REST APIs, authentication, business logic |
| **Artificial Intelligence** | RAG, LLM integration, document intelligence |
| **Database Engineering** | Relational modeling, data integrity, SQL |
| **Cybersecurity** | Secure application development, access control |
| **Business Automation** | Workflow optimization, system integration |

---

## How I Work

1. **Understand the problem first**, then choose the technology.
2. **Design around clear requirements** and well-defined responsibilities.
3. **Prefer readable, modular code** that others can extend.
4. **Verify AI-assisted code** through testing and technical review.
5. **Build in security, reliability, and data integrity** from the start.
6. **Document decisions** so the system stays understandable over time.

---

## Education

**Transport and Telecommunication Institute (TSI)**
*Bachelor of Science in Computer Science* · Riga, Latvia · *In progress*

<details>
<summary><b>Academic focus</b></summary>

- Algorithms and data structures
- Object-oriented programming
- Computer architecture and operating systems
- Computer networks and telecommunications
- Mathematics for computer science
- AI-assisted software engineering

</details>

---

## Hackathons & Practical Experience

| Event / Project | Role & Focus | Link |
| :--- | :--- | :--- |
| **UzHack 2026 — NBU RAG Challenge** | Built a multilingual financial document intelligence platform using RAG, semantic search, and structured data extraction | [FinRAG](https://github.com/Azizbek0770/UzHack-Hackaton) |
| **RobotHack 2026 — WARETRACE** | Industrial tech prototype exploring digital twins, warehouse operations, real-time systems, and AI-assisted decision support | [WARETRACE](https://github.com/Azizbek0770/WareTracePrototype) |

---

## Currently Leveling Up

- [x] Full-stack product development
- [x] RAG pipelines and LLM integration
- [x] Backend architecture and API design
- **ongoing** Advanced JS & TS and Python(Django and FastAPI)
- **ongoing** Automated testing and software reliability
- **ongoing** Computer science and mathematical foundations

---

## GitHub Activity

<div align="center">

<img height="170" src="https://github-readme-stats.vercel.app/api?username=Azizbek0770&show_icons=true&hide_border=true&theme=transparent&title_color=38BDF8&icon_color=38BDF8&text_color=94A3B8" alt="GitHub stats" />
<img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Azizbek0770&layout=compact&hide_border=true&theme=transparent&title_color=38BDF8&text_color=94A3B8" alt="Top languages" />

<br/>

<img width="95%" src="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=Azizbek0770&theme=github-compact&hide_border=true&area=true" alt="GitHub contribution activity" />

</div>

---

## Let's Connect

I'm open to **junior software developer or relative roles and internships** in:

`Full-Stack Development` · `Backend Development` · `Applied AI Engineering`

If you're building something interesting, or need a developer who cares about clean architecture and real-world impact, I'd love to talk.

<div align="center">

<a href="https://github.com/Azizbek0770">
  <img src="https://img.shields.io/badge/GitHub-24292F?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
</a>

<!-- Uncomment and replace with your actual LinkedIn URL.
<a href="https://www.linkedin.com/in/YOUR-LINKEDIN">
  <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
</a>
-->

<!-- Uncomment and replace with your professional email.
<a href="mailto:YOUR-EMAIL">
  <img src="https://img.shields.io/badge/Email-475569?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
</a>
-->

<br/><br/>

*Engineering with purpose. Learning continuously. Building for impact.*

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:334155,100:0F172A&height=100&section=footer" alt="" width="100%" />

</div>
