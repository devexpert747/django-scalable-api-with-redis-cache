# 🚀 Django Cache-Aside Microservice

A **production-ready Django microservice** demonstrating **cache-aside architecture** using caching, database fallback, and structured logging.

This project is designed to showcase **scalable backend design**, commonly used in high-performance systems.

---

## 📌 Features

* ⚡ Cache-Aside Pattern (Lazy Loading)
* 🧠 Intelligent Cache Handling (Hit / Miss)
* 🗄️ Database Fallback (Source of Truth)
* 🔄 Cache Update on Write
* 📝 Structured Logging
* 🧩 Service Layer Architecture (Microservice-ready)
* 🚀 Simple REST API (Django Views)

---

## 🏗️ Architecture

Client → API → Cache → Database

### Flow:

1. Request hits API
2. Check cache
3. If cache hit → return response
4. If cache miss → fetch from DB
5. Store in cache → return response

---

## 📂 Project Structure

```
django-cache-aside-microservice/
│
├── app/
│   ├── models.py
│   ├── views.py
│   ├── services/
│   │   └── product_service.py
│
├── project/
│   ├── settings.py
│   ├── urls.py
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone Repository

```
git clone https://github.com/your-username/django-cache-aside-microservice.git
cd django-cache-aside-microservice
```

### 2. Create Virtual Environment

```
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\\Scripts\\activate    # Windows
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Run Migrations

```
python manage.py makemigrations
python manage.py migrate
```

### 5. Start Server

```
python manage.py runserver
```

---

## 🧪 API Testing

### Create Sample Data

```
python manage.py shell
```

```python
from app.models import Product
Product.objects.create(name="Laptop", price=50000)
```

---

### Get Product (Cache Demo)

```
GET /product/1/
```

* First call → Cache MISS → DB hit
* Second call → Cache HIT 🚀

---

### Update Product

```
POST /product/1/update/
```

Body:

```json
{
  "name": "Updated Laptop",
  "price": 55000
}
```

✔ Updates DB
✔ Updates Cache

---

## 🧠 Cache Strategy Used

### ✅ Cache-Aside Pattern

* Application manages cache manually
* Most widely used in microservices

---

## 🔁 Cache Handling Logic

| Scenario      | Action            |
| ------------- | ----------------- |
| Cache Hit     | Return from cache |
| Cache Miss    | Fetch from DB     |
| After DB Read | Store in cache    |
| After Update  | Update cache      |

---

## 📝 Logging

* Logs cache hits/misses
* Tracks DB operations
* Helps debugging and monitoring

Example:

```
CACHE HIT for product 1
CACHE MISS for product 2
```

---

## ⚡ Future Enhancements

* 🔴 Redis Integration (instead of local cache)
* 🐳 Docker Setup
* ⚙️ Celery for async tasks
* 🔐 JWT Authentication
* 🚦 Rate Limiting
* 🌐 API Gateway Integration

---

## 💼 Use Cases

* High-performance APIs
* E-commerce systems
* Microservice architecture
* Scalable backend systems

---

## 🧑‍💻 Author

**Shantanu Mukherjee**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and use it for your learning or interviews!

---
