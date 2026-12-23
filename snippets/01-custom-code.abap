*& z_fact_custom_objects.abap - counts custom repository objects by type
REPORT z_fact_custom_objects.
SELECT object, COUNT(*) AS total
  FROM tadir
  WHERE pgmid = 'R3TR'
    AND ( obj_name LIKE 'Z%' OR obj_name LIKE 'Y%' )
  GROUP BY object
  ORDER BY total DESCENDING
  INTO TABLE @DATA(lt_count).
LOOP AT lt_count INTO DATA(ls_count).
  WRITE: / ls_count-object, ls_count-total.
ENDLOOP.
