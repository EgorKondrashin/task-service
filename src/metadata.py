TAG_METADATA = [
    {
        'name': 'Board | v1',
        'description': 'Operation with board v1.',
    },
    {
        'name': 'Column | v1',
        'description': 'Operation with column v1.',
    },
    {
        'name': 'Group | v1',
        'description': 'Operation with group v1.',
    },
    {
        'name': 'Sprint | v1',
        'description': 'Operation with sprint v1.',
    },
    {
        'name': 'Task | v1',
        'description': 'Operation with task v1.',
    },
    {
        'name': 'healthz',
        'description': 'Standard health check.',
    },
]

TITLE = 'FastAPI Task Service'
DESCRIPTION = 'Implemented on FastAPI.\n\n'
VERSION = '0.0.1'

ERRORS_MAP = {
    'mongo': 'Mongo connection failed',
    'postgres': 'PostgreSQL connection failed',
    'redis': 'Redis connection failed',
    'rabbit': 'RabbitMQ connection failed',
}
