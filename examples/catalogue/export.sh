#!/bin/sh
set -eu
products=$(psql -XAt -v ON_ERROR_STOP=1 -d webdevelopment -c "
    SELECT COALESCE(json_agg(p ORDER BY p.id), '[]'::json)
    FROM (SELECT id, name, quantity FROM product) AS p;
")
printf '%s\n' "$products" > public/products.json
