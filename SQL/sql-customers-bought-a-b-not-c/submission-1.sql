-- Write your query below

Select 
    c.customer_id,
    c.customer_name
From customers c 
Inner Join orders o on c.customer_id = o.customer_id
Where o.product_name in ('A', 'B', 'C')
Group by c.customer_id
Having
    Sum(Case When o.product_name = 'A' Then 1 Else 0 end) >= 1 and
    Sum(Case When o.product_name = 'B' Then 1 Else 0 end) >= 1 and
    Sum(Case When o.product_name = 'C' Then 1 Else 0 end) = 0
Order By c.customer_name