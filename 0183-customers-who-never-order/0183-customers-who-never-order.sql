# Write your MySQL query statement below
select name as Customers
from Customers
LEFT JOIN Orders on customers.id=Orders.customerId
where Orders.customerId IS NULL