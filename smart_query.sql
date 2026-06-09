WITH tb_lab AS (
    
    SELECT *,
        lag(date) OVER (PARTITION BY product ORDER BY date) AS previous_date
    FROM shopping_list
    ORDER BY product, date

)

SELECT * FROM tb_lab