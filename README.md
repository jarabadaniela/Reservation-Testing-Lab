# Reservation Testing Lab

Miniproyecto del Módulo II: automatización de pruebas unitarias con Pytest.

## Objetivo

Implementar la lógica de negocio de un sistema de reservas en memoria y verificar sus reglas mediante pruebas unitarias, sin FastAPI, Uvicorn, base de datos real ni APIs externas.

## Requisitos

- Python 3.12+
- Pytest

## Instalación

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

## Ejecutar las pruebas

```bash
python -m pytest -v
```

## Reglas verificadas

- Nombre mínimo de 3 caracteres.
- Servicios: asesoria, soporte y demostracion.
- Duraciones: 30 o 60 minutos.
- No se aceptan fechas pasadas.
- Solo lunes a viernes.
- Inicio desde las 08:00.
- Finalización máxima a las 17:00.
- No se permiten reservas duplicadas.
- Toda reserva válida queda `confirmed`.
- El código de confirmación se inyecta como dependencia controlable.

## Estructura

```text
reservation-testing-lab/
├── app/
│   ├── __init__.py
│   ├── exceptions.py
│   ├── validators.py
│   ├── repositories.py
│   └── reservation_service.py
├── tests/
│   ├── conftest.py
│   ├── test_validators.py
│   └── test_reservation_service.py
├── .gitignore
├── pyproject.toml
├── requirements-dev.txt
└── README.md
```

## Enfoque de pruebas

Las pruebas usan Arrange-Act-Assert, `pytest.raises`, `pytest.mark.parametrize` y fixtures para mantener independencia y reducir duplicación.
