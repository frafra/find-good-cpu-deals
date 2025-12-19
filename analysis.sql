select *,
    round("performance_cpubenchmark"/"price_nok", 2) as "value"
from 'output.json'
order by value desc
limit 10