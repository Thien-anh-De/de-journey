--184 database leetcode
-- cte + join

with max_salary as(
    select departmentId, max(salary) as max_salary from Employee
    group by departmentId
)
select d.name as Department, e.name as Employee , m.max_salary as Salary 
from Employee e 
join max_salary m on m.departmentId = e.departmentId
and e.salary = m.max_salary
join Department d on e.departmentId = d.id