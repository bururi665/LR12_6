SELECT c.id, c.name, COUNT(d.id) AS deals, SUM(d.amount) AS total
FROM clients c
JOIN deals d ON d.parent_id = c.id
WHERE d.stage = 'won'
GROUP BY c.id, c.name
ORDER BY total DESC
LIMIT 10
