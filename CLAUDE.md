# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Módulo custom de Odoo 17 (`addons/room_booking`) para reservar salas con vista calendario y control de solapamientos. Solo se ejecuta en local; no se despliega en el mini PC.

## Comandos

```bash
docker compose up -d      # Postgres 15 + Odoo 17; crea la base room_booking e instala el módulo (-i)
                          # http://localhost:8069

# Aplicar cambios del módulo (modelos, vistas, datos, seguridad)
docker compose exec odoo odoo -d room_booking -u room_booking --stop-after-init \
  --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons
docker compose restart odoo
```

`./addons` está montado en `/mnt/extra-addons`. Cambios solo en métodos Python requieren reiniciar Odoo; cambios en campos, XML o CSV requieren además `-u room_booking`. No hay tests.

## Arquitectura

- `room.room` (sala: capacidad, ubicación, equipamiento; `booking_count` + smart button a sus reservas) y `room.booking` (hereda `mail.thread` y `mail.activity.mixin` para el chatter).
- Reglas de negocio en `room_booking.py` como `@api.constrains`: `_check_overlap` (sin solapes por sala, ignorando las canceladas) y `_check_capacity` (aforo), más `_sql_constraints`. Estados `draft → confirmed → cancelled` con `action_confirm` / `action_cancel` / `action_reset_draft`.
- La referencia `RB-YYYY-NNNN` viene de la secuencia en `data/room_booking_sequence.xml`; `data/room_room_demo.xml` crea 3 salas demo.
- Todo modelo nuevo necesita su línea en `security/ir.model.access.csv` y su fichero en la lista `data` de `__manifest__.py` (el orden importa: seguridad y datos antes que vistas y menús).
- Sintaxis de Odoo 17: vistas de lista con `<tree>` y `invisible`/`readonly` como expresiones Python en vez de `attrs`/`states`.
