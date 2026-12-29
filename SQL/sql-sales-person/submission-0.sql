-- Write your query below
Select 
    sp.name
From sales_person sp
Where sp.name not in (
    Select
        sp.name
    From sales_person as sp
    left join orders o on sp.sales_id = o.sales_id
    left join company c on c.com_id = o.com_id
    Where c.name = 'CRIMSON'
);