-- Write your query below

update salary
set sex = case
    when sex = 'f' then 'm'
    when sex = 'm' then 'f'
    else sex
End;

select * from salary;