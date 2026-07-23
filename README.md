# room-booking-odoo

Módulo custom para Odoo 17: gestión de reservas de salas con vista de calendario y control automático de solapamientos.

## Funcionalidad

- **Salas** (`room.room`): nombre, capacidad, ubicación, equipamiento.
- **Reservas** (`room.booking`): sala, solicitante, responsable, fecha inicio/fin, nº de asistentes.
- Vista de **calendario** (semana/mes) coloreada por sala.
- Validación automática: no permite solapar reservas de la misma sala, ni superar el aforo.
- Flujo de estados: borrador → confirmada → cancelada.
- Chatter (mail.thread) en las reservas para seguimiento de cambios.

## Levantar en local

```bash
docker compose up -d
```

Esto arranca Postgres + Odoo 17, crea la base `room_booking` e instala el módulo automáticamente
(montado desde `./addons`).

Accede en http://localhost:8069 — primer arranque te pedirá crear el usuario admin de esa base.

## Reinstalar / actualizar el módulo tras cambios

```bash
docker compose exec odoo odoo -d room_booking -u room_booking --stop-after-init \
  --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons
docker compose restart odoo
```

## Estructura

```
addons/room_booking/
├── __manifest__.py
├── models/          # room.room, room.booking
├── views/            # form, list, calendar, menús
├── security/         # ir.model.access.csv
└── data/              # secuencia RB-YYYY-NNNN + 3 salas demo
```
