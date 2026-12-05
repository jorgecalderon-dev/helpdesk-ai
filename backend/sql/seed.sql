-- Initial data. It is safe to run this file more than once.

INSERT INTO categories (name)
VALUES
    ('Hardware'),
    ('Software'),
    ('Red'),
    ('Accesos y cuentas'),
    ('Otros')
ON CONFLICT (name) DO NOTHING;
