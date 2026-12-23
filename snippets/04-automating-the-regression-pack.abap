*& Test class pattern for a custom discount calculation
CLASS ltcl_discount DEFINITION FOR TESTING
  DURATION SHORT RISK LEVEL HARMLESS.
  PRIVATE SECTION.
    METHODS large_order FOR TESTING.
ENDCLASS.

CLASS ltcl_discount IMPLEMENTATION.
  METHOD large_order.
    cl_abap_unit_assert=>assert_equals(
      exp = '50.00'
      act = zcl_discount=>calculate( iv_value = '1000.00' ) ).
  ENDMETHOD.
ENDCLASS.
