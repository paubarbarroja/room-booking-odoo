{
    'name': 'Room Booking',
    'version': '17.0.1.0.0',
    'category': 'Services',
    'summary': 'Gestión de reservas de salas con calendario y control de solapamientos',
    'description': """
Room Booking
============
Módulo custom para gestionar la reserva de salas de reuniones:

- Ficha de salas (capacidad, ubicación, equipamiento)
- Reservas con vista de calendario
- Control automático de solapamientos por sala
- Flujo de estados: borrador -> confirmada -> cancelada
""",
    'author': 'Pau Barbarroja',
    'depends': ['base', 'mail', 'calendar'],
    'data': [
        'security/ir.model.access.csv',
        'data/room_booking_sequence.xml',
        'data/room_room_demo.xml',
        'views/room_room_views.xml',
        'views/room_booking_views.xml',
        'views/room_booking_menus.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
