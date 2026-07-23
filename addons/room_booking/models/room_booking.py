from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError


class RoomBooking(models.Model):
    _name = 'room.booking'
    _description = 'Reserva de sala'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date_start desc'
    _rec_name = 'name'

    name = fields.Char(string='Referencia', required=True, copy=False,
                        default=lambda self: self.env['ir.sequence'].next_by_code('room.booking') or '/')
    room_id = fields.Many2one('room.room', string='Sala', required=True, tracking=True, ondelete='restrict')
    partner_id = fields.Many2one('res.partner', string='Solicitante', tracking=True)
    user_id = fields.Many2one('res.users', string='Responsable', default=lambda self: self.env.user, tracking=True)
    date_start = fields.Datetime(string='Inicio', required=True, tracking=True)
    date_end = fields.Datetime(string='Fin', required=True, tracking=True)
    description = fields.Text(string='Motivo')
    attendee_count = fields.Integer(string='Asistentes', default=1)
    color = fields.Integer(related='room_id.color', store=True)
    state = fields.Selection([
        ('draft', 'Borrador'),
        ('confirmed', 'Confirmada'),
        ('cancelled', 'Cancelada'),
    ], default='draft', tracking=True)

    _sql_constraints = [
        ('date_check', 'CHECK(date_end > date_start)', 'La fecha de fin debe ser posterior a la fecha de inicio.'),
    ]

    @api.constrains('room_id', 'date_start', 'date_end', 'state')
    def _check_overlap(self):
        for booking in self:
            if booking.state == 'cancelled':
                continue
            domain = [
                ('id', '!=', booking.id),
                ('room_id', '=', booking.room_id.id),
                ('state', '!=', 'cancelled'),
                ('date_start', '<', booking.date_end),
                ('date_end', '>', booking.date_start),
            ]
            conflict = self.search(domain, limit=1)
            if conflict:
                raise ValidationError(
                    "La sala '%s' ya está reservada en ese horario (reserva %s)."
                    % (booking.room_id.name, conflict.name)
                )

    @api.constrains('attendee_count', 'room_id')
    def _check_capacity(self):
        for booking in self:
            if booking.room_id.capacity and booking.attendee_count > booking.room_id.capacity:
                raise ValidationError(
                    "La sala '%s' tiene capacidad para %d personas (has indicado %d)."
                    % (booking.room_id.name, booking.room_id.capacity, booking.attendee_count)
                )

    def action_confirm(self):
        for booking in self:
            if booking.state != 'draft':
                raise UserError("Solo se pueden confirmar reservas en borrador.")
            booking.state = 'confirmed'

    def action_cancel(self):
        for booking in self:
            booking.state = 'cancelled'

    def action_reset_draft(self):
        for booking in self:
            booking.state = 'draft'
