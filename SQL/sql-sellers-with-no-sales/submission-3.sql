-- Write your query below
-- Write a query to find the names of all sellers who did not make any sales in the year 2020.

select 
    s.seller_name
From seller s
Where (s.seller_name, s.seller_id) not in (
    select 
        s.seller_name,
        s.seller_id
    From seller s
    inner join orders o on s.seller_id = o.seller_id
    where extract(year from o.sale_date) = 2020 
)
order by s.seller_name asc;