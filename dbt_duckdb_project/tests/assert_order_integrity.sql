with facts as (
    select * from {{ ref('fct_orders') }}
),
invalid as (
    select f.order_id
    from facts f
    left join {{ ref('dim_customers') }} c on f.customer_id = c.customer_id
    left join {{ ref('dim_products') }} p on f.product_id = p.product_id
    where f.order_id is null or c.customer_id is null or p.product_id is null
       or f.quantity is null or f.quantity <= 0
       or f.total is null or f.price is null or f.price < 0
       or f.total != f.quantity * f.price
    union all
    select order_id from facts group by order_id having count(*) > 1
)
select * from invalid
