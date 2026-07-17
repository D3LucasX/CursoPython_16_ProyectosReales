# Proyecto día 7 - Sistema de autenticación seguro (hashlib + secrets + hmac)

## Enunciado

Vas a construir, paso a paso, un pequeño sistema de autenticación como los
que se usan de verdad, usando **solo librería estándar** de Python
(`hashlib`, `secrets`, `hmac`). Antes de empezar, lee `teoria.md` en esta
misma carpeta: ahí están explicadas las tres librerías con ejemplos.

Vas a guardar los usuarios en un diccionario con esta forma:

```python
usuarios = {
    "ana": {"salt": "...", "hash": "..."},
    "luis": {"salt": "...", "hash": "..."},
}
```

Tu programa debe resolver, en este orden, las siguientes peticiones:

1. **Registro de usuario**: crea una función `registrar_usuario(usuarios,
   nombre, contrasena)` que:
   - Genere un *salt* aleatorio y seguro con `secrets` (usa
     `secrets.token_hex(8)`, por ejemplo).
   - Calcule el hash SHA-256 de `salt + contrasena` con `hashlib`.
   - Guarde `{"salt": salt, "hash": hash}` en el diccionario `usuarios`,
     bajo la clave `nombre`.
   - Si el nombre de usuario ya existe, no debe sobrescribirlo: avisa de
     que ya está en uso.

   Registra al menos 3 usuarios con contraseñas distintas para probar el
   resto del programa.

2. **Verificación de login**: crea una función `verificar_login(usuarios,
   nombre, contrasena_introducida)` que:
   - Si el usuario no existe, devuelva `False`.
   - Si existe, recalcule el hash usando el `salt` guardado de ese usuario
     y la `contrasena_introducida`, y lo compare con el `hash` guardado
     usando `hmac.compare_digest` (no con `==`).
   - Devuelva `True` o `False` según coincida o no.

   Prueba la función con una contraseña correcta y con una incorrecta para
   comprobar que ambos casos funcionan.

3. **Demostración de por qué el salt importa**: registra dos usuarios
   distintos con **la misma contraseña**. Imprime el `hash` guardado de
   cada uno y comprueba (imprimiendo `True`/`False`) que, aunque la
   contraseña sea idéntica, los hashes guardados son diferentes gracias al
   salt.

4. **Generación de tokens de sesión**: crea una función
   `generar_token_sesion()` que devuelva un token aleatorio y seguro de 32
   caracteres en formato URL-safe usando `secrets`. Simula que, cada vez
   que `verificar_login` devuelve `True`, se genera y se imprime un token
   de sesión nuevo para ese usuario (dos llamadas de login del mismo
   usuario deben dar tokens **distintos** entre sí).

5. **Firma e integridad de un mensaje (HMAC)**: imagina que tu programa
   envía notificaciones a un servicio externo y necesita firmarlas para que
   el receptor confíe en ellas. Crea una función `firmar_mensaje(mensaje,
   clave_secreta)` que devuelva la firma HMAC-SHA256 del mensaje, y otra
   función `mensaje_es_valido(mensaje, firma, clave_secreta)` que
   recalcule la firma y la compare de forma segura con `hmac.compare_digest`.
   Demuestra que:
   - Un mensaje firmado y verificado con la misma clave da `True`.
   - Si cambias una sola letra del mensaje después de firmarlo, la
     verificación da `False`.
   - Si usas una `clave_secreta` distinta para verificar, también da
     `False`.

## Pistas

- Recuerda que `hashlib.sha256(...)` necesita `bytes`, no `str`. Si tienes
  un `str`, conviértelo con `.encode()` antes de pasarlo.
- El *salt* se guarda en texto plano junto al hash: no es un secreto, solo
  necesita ser distinto para cada usuario. Puedes guardarlo directamente
  como `str` (lo que devuelve `secrets.token_hex()` ya es un `str`).
- Para el punto 2, la lógica es: `hashlib.sha256((salt +
  contrasena_introducida).encode()).hexdigest()` y comparar ese resultado
  con el hash guardado.
- `hmac.compare_digest(a, b)` funciona igual de bien para comparar dos
  hashes de `hashlib` que para comparar dos firmas de `hmac`: en ambos
  casos son cadenas de texto y quieres una comparación a tiempo constante.
- Para el punto 5, `hmac.new()` pide la clave y el mensaje en `bytes`
  (usa `.encode()`), y el algoritmo de hash como tercer argumento
  (`hashlib.sha256`, sin paréntesis, se lo pasas como referencia a la
  función).
- Aprovecha lo que ya dominas de días anteriores: sigue guardando todo en
  diccionarios, sigue iterando con `.items()`, y usa funciones para no
  repetir código, como hiciste con `quitarTildes` en el proyecto del
  gimnasio.
