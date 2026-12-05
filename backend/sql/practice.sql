-- Practice queries with fake data. Select one block and run it, in order.

-- 1. Create a test user
INSERT INTO users (name, email, password_hash)
VALUES ('Test User', 'test@example.com', 'not-a-real-hash');

-- 2. Create a test ticket for that user
INSERT INTO tickets (title, description, priority, category_id, created_by)
VALUES (
    'No internet',
    'My computer cannot connect to the network.',
    'high',
    (SELECT id FROM categories WHERE name = 'Red'),
    (SELECT id FROM users WHERE email = 'test@example.com')
);

-- 3. JOIN: show each ticket with its category and author
SELECT t.id, t.title, t.status, c.name AS category, u.name AS author
FROM tickets AS t
LEFT JOIN categories AS c ON c.id = t.category_id
JOIN users AS u ON u.id = t.created_by;

-- 4. GROUP BY: count tickets by status
SELECT status, COUNT(*) AS total
FROM tickets
GROUP BY status;

-- 5. This one must FAIL: 'urgent' is not a valid priority
UPDATE tickets SET priority = 'urgent' WHERE title = 'No internet';

-- 6. Clean up the test data
DELETE FROM tickets
WHERE created_by = (SELECT id FROM users WHERE email = 'test@example.com');

DELETE FROM users WHERE email = 'test@example.com';
