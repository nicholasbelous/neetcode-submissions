-- Write your query below

Select
    c.name
From customers c
Where c.name not in (
    Select
        c.name
    From customers c
    right join orders o on o.customer_id = c.id
)