# 📦 Full-Stack Asset Tracker (Django + Vue.js)

![Docker](https://img.shields.io/badge/Docker-Enabled-blue?logo=docker)
![Django](https://img.shields.io/badge/Backend-Django_4.x-092e20?logo=django)
![Vue.js](https://img.shields.io/badge/Frontend-Vue.js_2-4fc08d?logo=vuedotjs)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-336791?logo=postgresql)

> **A professional internal tool to track company assets, showcasing a containerized full-stack architecture.**

### 🏛️ System Architecture

This project is built using a **decoupled microservices approach**, where the frontend and backend live in separate containers and communicate via a RESTful API.



* **Frontend:** Vue.js 2 Single Page Application (SPA).
* **Backend:** Django REST Framework (DRF) providing a secure API.
* **Database:** PostgreSQL for persistent relational data.
* **Orchestration:** Docker Compose manages the networking and volume persistence between services.

---

### ✨ Key Features (Roadmap)

- [x] **Containerized Setup:** Full environment orchestration with Docker.
- [ ] **REST API:** Secure endpoints for Asset CRUD operations.
- [ ] **Authentication:** Token-based security for internal access.
- [ ] **Reactive UI:** Dashboard to filter and manage assets in real-time.

---

### 🚀 Getting Started

#### Prerequisites
- Docker and Docker Compose installed.

#### Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd asset-tracker
    ```

2.  **Launch the environment:**
    ```bash
    # This will build images and start DB + Backend
    docker-compose up --build
    ```

3.  **Run Migrations:**
    ```bash
    # Prepare the database schema
    docker-compose exec backend python manage.py migrate
    ```

The API will be available at `http://localhost:8000/`.

---

### 🛠️ Tech Stack Decisions

* **Django:** Chosen for its "batteries-included" approach and robust ORM.
* **CORS Headers:** Implemented to allow secure communication between the Vue.js frontend and the Django API.
* **Docker Volumes:** Used to ensure PostgreSQL data persists even if the containers are removed.

---

### 👤 Author
**[Your Name]** - Technical Project Manager