*& z_sort_check: reads with an explicit order instead of relying on the database
REPORT z_sort_check.

SELECT matnr, werks, lgort
  FROM mard
  ORDER BY PRIMARY KEY
  INTO TABLE @DATA(lt_stock)
  UP TO 1000 ROWS.

cl_demo_output=>display( lt_stock ).
