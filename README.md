# 🏥 SmartMed Nexus

Sistema ERP inteligente para la gestión centralizada de inventarios, trazabilidad y asistencia técnica automatizada en empresas de distribución de equipos médicos.

**Empresa:** EvolucionMedic S.R.L.  
**Hackathon:** Wolf Tank Challenge 2026

---

## Stack Tecnológico

| Capa | Tecnología |
|------|-----------|
| Frontend | Vue.js 3 + Vite + Tailwind CSS + Pinia |
| Backend | Django 5.1 + Django REST Framework + JWT |
| Base de datos | PostgreSQL (Supabase) |
| IA | Gemini API |

---

## Setup rápido

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Linux/Mac
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

> ⚠️ Necesitas el archivo `.env` en `backend/`. Pedir credenciales al PM.

---

## Estructura del proyecto

```
smartmed-nexus/
├── backend/          # Django + DRF
├── frontend/         # Vue.js 3
├── .gitignore
└── README.md
```

---

## Equipo

| Rol | Área |
|-----|------|
| PM | Gestión, documentación, presentación |
| Dev 1 | Backend: Inventario, Importaciones |
| Dev 2 | Backend: Ventas, Usuarios, IA |
| Dev 3 | Frontend: Login, Inventario, Dashboard |
| Dev 4 | Frontend: Importaciones, Ventas, Documentos |

---

## Ramas

```
main         → entregas estables
develop      → integración
feature/devX → rama personal
```
