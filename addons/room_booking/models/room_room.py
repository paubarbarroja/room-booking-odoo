from odoo import models, fields


class RoomRoom(models.Model):
    _name = 'room.room'
    _description = 'Sala de reuniones'
    _order = 'name'

    name = fields.Char(string='Nombre', required=True)
    active = fields.Boolean(default=True)
    capacity = fields.Integer(string='Capacidad', default=4)
    location = fields.Char(string='Ubicación')
    equipment = fields.Text(string='Equipamiento')
    color = fields.Integer(string='Color')
    booking_ids = fields.One2many('room.booking', 'room_id', string='Reservas')
    booking_count = fields.Integer(compute='_compute_booking_count')

    def _compute_booking_count(self):
        for room in self:
            room.booking_count = len(room.booking_ids)

    def action_view_bookings(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Reservas',
            'res_model': 'room.booking',
            'view_mode': 'calendar,list,form',
            'domain': [('room_id', '=', self.id)],
            'context': {'default_room_id': self.id},
        }
