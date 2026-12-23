*& z_fact_rfc_destinations.abap - lists RFC destinations and their type
REPORT z_fact_rfc_destinations.
SELECT rfcdest, rfctype FROM rfcdes
  ORDER BY rfctype, rfcdest
  INTO TABLE @DATA(lt_dest).
LOOP AT lt_dest INTO DATA(ls_dest).
  WRITE: / ls_dest-rfctype, ls_dest-rfcdest.
ENDLOOP.
