# Referencia de casos de prueba funcionales

Los casos se ejecutan automáticamente con `unittest`. Cada identificador enlaza
un flujo funcional con el método que lo comprueba.

## Lote 1: operaciones numéricas

| Caso | Flujo y datos | Resultado esperado | Prueba automatizada |
| --- | --- | --- | --- |
| NUM-01 | Obtener el máximo de `[4, 9, 2, 9, 1]`. | `9`; los valores repetidos no cambian el máximo. | `test_maximum_returns_greatest_value` |
| NUM-02 | Obtener el máximo de `[-8, -3, -12]`. | `-3`, aun cuando todos los valores son negativos. | `test_maximum_handles_all_negative_values` |
| NUM-03 | Sumar una lista vacía. | `0`. | `test_sum_list_returns_zero_for_empty_list` |
| NUM-04 | Sumar `[2, 3, 4]` y `[1.5, 2, 0.5]`. | `9` y `4.0`, respectivamente. | `test_sum_list_adds_integer_and_float_values` |

## Lote 2: búsqueda y transformación de listas

| Caso | Flujo y datos | Resultado esperado | Prueba automatizada |
| --- | --- | --- | --- |
| LIST-01 | Buscar `"b"` en `["a", "b", "c"]`. | `True`. | `test_verify_presence_finds_existing_item` |
| LIST-02 | Buscar `4` en `[1, 2, 3]`. | `False`. | `test_verify_presence_returns_false_for_missing_item` |
| LIST-03 | Buscar un elemento en una lista vacía. | `False`. | `test_verify_presence_returns_false_for_empty_list` |
| LIST-04 | Eliminar duplicados de `[3, 1, 3, 2, 1, 3]`. | Una lista ordenada sin duplicados: `[1, 2, 3]`. | `test_remove_duplicated_returns_sorted_unique_values` |
| LIST-05 | Eliminar duplicados de `[3, 1, 3]`. | Devolver `[1, 3]` sin modificar la lista original ni devolver la misma instancia. | `test_remove_duplicated_keeps_input_unchanged` |
| LIST-06 | Transformar `[]` y `[4, 2, 1]`. | Devolver `[]` y `[1, 2, 4]`. | `test_remove_duplicated_handles_empty_and_unique_lists` |

`maximum` requiere al menos un elemento; la lista vacía queda fuera de su
precondición. El contrato comprobado para `removeDuplicated` conserva el orden
ascendente de la salida y deja intacta la lista de entrada.
