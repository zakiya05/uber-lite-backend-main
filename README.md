# 🚕 Uber-Lite Backend API

A real-time ride-sharing backend API built with FastAPI, PostgreSQL, Redis, and Docker, demonstrating key system design and backend engineering concepts.

---

## ✨ What it is

This project is a backend service that simulates the core functionality of a ride-sharing app like Uber. It provides a complete system for:

-   👤 **User Management**: Secure registration and login for riders and drivers using JWT authentication.
-   📍 **Real-Time Matching**: Drivers broadcast their live locations, and riders are matched with the nearest available driver using Redis geospatial indexes.
-   🚗 **Trip Lifecycle**: A stateful system tracks a trip from `requested` -> `in_progress` -> `completed` or `cancelled`.

---

## 🛠️ Tech Stack

-   **Backend**: **Python** with **FastAPI** for high-performance, asynchronous API development.
-   **Database**:
    -   **PostgreSQL**: For storing persistent user and trip data.
    -   **Redis**: For caching live driver locations for millisecond-fast lookups.
-   **Authentication**: **JWT** (JSON Web Tokens) for secure, stateless authentication.
-   **Containerization**: **Docker** & **Docker Compose** for creating a consistent, isolated development environment.
-   **Testing**: **Pytest** for robust, automated unit and integration tests.

---

## 🚀 Getting Started

### Prerequisites

-   Docker and Docker Compose
-   Python 3.11+

### Local Setup

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YourUsername/uber-lite-backend.git](https://github.com/YourUsername/uber-lite-backend.git)
    cd uber-lite-backend
    ```

2.  **Run the application with Docker Compose:**
    ```bash
    docker compose up --build
    ```

3.  **The API is now live!**
    -   Access the interactive documentation at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).
    -   The welcome page is at [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

---

## 🗺️ API Endpoints

All endpoints are documented and testable via the interactive Swagger UI.

-   `/docs`: Interactive API Documentation.
-   `/auth/...`: Endpoints for user registration and login.
-   `/driver/...`: Endpoints for drivers to update their location and manage trips.
-   `/rider/...`: Endpoints for riders to request and manage trips.
-   `/trips/...`: Endpoints for getting the status of a specific trip.
