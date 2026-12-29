-- Write your query below

Select
    employee_id,
    Case 
        When employee_id % 2 = 1 and name Not Like 'M%' Then salary
        Else 0
    End as bonus
From employees
order by employee_id;