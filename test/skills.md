# Pautas para testear

- Usa `unittest` de la biblioteca estándar para que los lotes no requieran
  dependencias externas.
- Agrupa las pruebas por flujo funcional relacionado y nombra cada método
  `test_<comportamiento>`.
- Comprueba resultados observables y límites relevantes: listas vacías,
  valores negativos, elementos ausentes, duplicados y efectos sobre la entrada.
- Mantén cada prueba independiente; prepara datos locales y no dependas del
  orden de ejecución ni de estado compartido.
- Escribe los casos de referencia en `casos_prueba_funcionales.md` y vincula
  cada caso con el método automatizado que lo verifica.
- Ejecuta todos los lotes desde la raíz del repositorio:

  ```powershell
  python -m unittest discover -s test -p "test_*.py" -v
  ```

- Si cambia un contrato funcional, actualiza el caso de referencia y la prueba
  correspondiente en el mismo cambio.
- Si encuentras nuevos archivos en la carpeta de fuctions, determina a que flujo funcional corresponde, valida si tiene test asociados y crea los test correspondientes si fuera el caso junto con su automatizacion.
