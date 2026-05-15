PROYECTO EN DESAROLLO

---

# 🐱 Catfé Miau

Catfé Miau es una aplicación web desarrollada con Django enfocada en la gestión de un café de gatos ubicado en Medellín.  
El proyecto busca combinar la experiencia de una cafetería temática con un espacio de adopción responsable y bienestar animal.

Además de funcionar como cafetería, Catfé Miau promueve el cuidado de gatos rescatados y ofrece un ambiente cómodo para clientes, estudiantes y personas que trabajan remotamente.

---

# ✨ Características

- Gestión de usuarios
- Sistema de autenticación
- Administración de gatos disponibles para adopción
- Gestión de productos y servicios del café
- Panel administrativo con Django Admin
- Base de datos relacional
- Arquitectura MVC/MVT usando Django
- Variables de entorno con `.env`

---

# 🛠️ Tecnologías utilizadas

- Python
- Django
- HTML5
- CSS3
- JavaScript
- PostgreSQL
- Git & GitHub

---

# 📂 Estructura del proyecto

```bash
catfe-miau/
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── catfe_miau/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── ...
│
├── apps/
│   ├── usuarios/
│   ├── gatos/
│   ├── adopciones/
│   └── cafeteria/
