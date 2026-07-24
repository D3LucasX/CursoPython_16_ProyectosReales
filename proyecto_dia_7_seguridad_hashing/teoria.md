# Día 7 - Fundamentos de criptografía práctica en Python

## Por qué este pack y no otro

En ciberseguridad, casi todo lo que tocas a nivel de código gira en torno a
tres preguntas:

1. ¿Cómo guardo un dato sensible (contraseña, archivo) sin guardar el
   original? → **`hashlib`**
2. ¿Cómo genero algo impredecible (token, contraseña temporal, clave de
   sesión) que un atacante no pueda adivinar? → **`secrets`**
3. ¿Cómo compruebo que un mensaje no ha sido manipulado y que viene de
   quien dice venir? → **`hmac`**

Las tres son de la **librería estándar de Python** (no hace falta `pip
install` nada) y son la base sobre la que luego se construyen librerías más
avanzadas como `cryptography` o `bcrypt`. Aprenderlas bien primero te va a
hacer mucho más fácil entender esas otras después.

---

## 1. `hashlib` — funciones de hash (huellas digitales de datos)

Un **hash** es una función que coge una cantidad de datos cualquiera (una
palabra, un archivo entero, lo que sea) y devuelve una cadena de longitud
fija que actúa como su "huella digital". Tiene tres propiedades clave:

- **Determinista**: el mismo dato de entrada siempre da el mismo hash.
- **Unidireccional**: no se puede "deshacer" el hash para recuperar el dato
  original (por eso no es lo mismo que cifrar).
- **Efecto avalancha**: cambiar un solo carácter de la entrada cambia
  completamente el hash de salida.

### Para qué se usa en ciberseguridad

- **Guardar contraseñas**: nunca se guarda la contraseña real en una base
  de datos, se guarda su hash. Cuando el usuario inicia sesión, se hashea
  lo que escribe y se compara con el hash guardado.
- **Verificar integridad de archivos**: si descargas un archivo y su hash
  no coincide con el hash oficial publicado, el archivo se ha corrompido o
  manipulado.
- **Detectar duplicados** sin comparar el contenido completo.

### Cómo se usa

```python
import hashlib

texto = "MiContraseñaSecreta123"

# Crea el objeto hash con el algoritmo que quieras (sha256 es el estándar
# recomendado hoy en día; md5 y sha1 están rotos y NO se deben usar para
# seguridad, aunque los sigas viendo en código antiguo)
hash_objeto = hashlib.sha256(texto.encode())  # encode() pasa el str a bytes

# .hexdigest() te da el hash como una cadena de texto legible en hexadecimal
print(hash_objeto.hexdigest())
# 'e5e9fa1ba31ecd1ae84f75caaa474f3a663f05f4...' (64 caracteres para sha256)

# Forma corta, todo en una línea:
print(hashlib.sha256(texto.encode()).hexdigest())
```

Para hashear un archivo entero (por ejemplo, para comprobar su integridad),
se lee en trozos (`chunks`) para no cargarlo todo en memoria de golpe:

```python
def hash_de_archivo(ruta):
    hasher = hashlib.sha256()
    with open(ruta, "rb") as archivo:          # "rb" = leer en binario
        for bloque in iter(lambda: archivo.read(4096), b""):
            hasher.update(bloque)
    return hasher.hexdigest()
```

### El problema de hashear "a pelo" y la solución: el *salt*

Si dos usuarios usan la misma contraseña, `hashlib.sha256("1234".encode())`
da **el mismo hash** para los dos. Eso es peligroso: un atacante con una
tabla de hashes precalculados de contraseñas comunes ("rainbow table")
puede reconocer contraseñas populares al instante.

La solución es añadir un **salt**: una cadena aleatoria distinta para cada
usuario que se mezcla con la contraseña antes de hashear. Así, aunque dos
personas usen "1234", sus hashes finales serán completamente distintos.

```python
salt = "x7Gv9!"  # en la práctica, este salt se genera con secrets (ver abajo)
hash_con_salt = hashlib.sha256((salt + texto).encode()).hexdigest()
```

El salt no es secreto: se guarda junto al hash (normalmente en la misma
fila de la base de datos), porque hace falta para volver a calcular el hash
cuando el usuario intente iniciar sesión otra vez.

---

## 2. `secrets` — aleatoriedad segura para criptografía

Python tiene el módulo `random`, que ya conoces (`random.randint`,
`random.choice`...). **`random` NO es seguro para nada relacionado con
seguridad**, porque su generador de números es predecible: si un atacante
observa suficientes valores generados, puede llegar a predecir los
siguientes. Es genial para juegos o simulaciones, pero un desastre para
generar contraseñas, tokens o claves.

Para eso existe `secrets`, que usa una fuente de aleatoriedad del sistema
operativo diseñada específicamente para que sea impredecible.

### Para qué se usa

- Generar **tokens de sesión** (lo que recibe tu navegador tras iniciar
  sesión en una web).
- Generar **contraseñas temporales** o de recuperación.
- Generar el **salt** que mencionamos arriba para `hashlib`.
- Comparar cadenas sensibles de forma segura (ver `secrets.compare_digest`,
  aunque para HMAC usaremos la versión de `hmac`, que hace lo mismo).

### Cómo se usa

```python
import secrets

# Genera n bytes aleatorios seguros y los da como texto hexadecimal
token = secrets.token_hex(16)     # 16 bytes -> 32 caracteres hex
print(token)   # '4f3c9a8e1b2d7f60...'

# Igual, pero en formato URL-safe (útil para enlaces de "resetear contraseña")
token_url = secrets.token_urlsafe(16)
print(token_url)   # 'kQ2f9XeZ3mP...'

# Elegir un elemento al azar de forma segura (equivalente seguro a random.choice)
alfabeto = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
caracter_seguro = secrets.choice(alfabeto)

# Generar una contraseña aleatoria segura de 12 caracteres
contrasena = "".join(secrets.choice(alfabeto) for _ in range(12))
```

**Regla de oro**: si el número aleatorio que generas va a proteger algo
(una sesión, una contraseña, una clave), usa `secrets`. Si es para un juego
o una simulación sin implicaciones de seguridad, `random` está bien.

---

## 3. `hmac` — verificar integridad y autenticidad de un mensaje

`hmac` (Hash-based Message Authentication Code) combina un hash con una
**clave secreta compartida**. Sirve para responder a la pregunta: *"¿este
mensaje viene realmente de quien dice venir, y no ha sido alterado por el
camino?"*

Es la base de cosas como la firma de webhooks (por ejemplo, cuando Stripe o
GitHub te envían una notificación HTTP, la firman con HMAC para que puedas
verificar que viene realmente de ellos y no de un impostor).

### Cómo se usa

```python
import hmac
import hashlib

clave_secreta = b"clave-compartida-entre-ambos"   # ambas partes la conocen
mensaje = b"transferir 100 euros a Ana"

# Quien envía el mensaje genera la firma:
firma = hmac.new(clave_secreta, mensaje, hashlib.sha256).hexdigest()
print(firma)

# Quien recibe el mensaje, vuelve a calcular la firma con la misma clave
# y el mensaje recibido, y la compara con la firma que le mandaron:
firma_esperada = hmac.new(clave_secreta, mensaje, hashlib.sha256).hexdigest()

# NUNCA compares firmas con == a pelo. Usa hmac.compare_digest():
# compara en un tiempo constante, para que un atacante no pueda deducir
# la firma correcta midiendo cuánto tarda la comparación (timing attack).
if hmac.compare_digest(firma, firma_esperada):
    print("Mensaje auténtico y sin manipular")
else:
    print("¡Alerta! El mensaje no es de fiar")
```

Si un atacante cambia una sola letra del `mensaje` sin conocer la
`clave_secreta`, la firma que calcule no coincidirá nunca con la original.

---

## Resumen mental para quedarte con esto

| Módulo | Pregunta que responde | Ejemplo típico |
|---|---|---|
| `hashlib` | ¿Cuál es la huella digital de este dato? | Guardar contraseñas, comprobar integridad de un archivo |
| `secrets` | ¿Cómo genero algo impredecible? | Tokens de sesión, salts, contraseñas temporales |
| `hmac` | ¿Este mensaje es auténtico y no ha sido tocado? | Verificar webhooks, firmar peticiones API |

Con estas tres piezas ya puedes construir un sistema de login realista:
`secrets` genera el salt, `hashlib` hashea la contraseña con ese salt, y
`hmac` (o `secrets.compare_digest`) compara de forma segura sin filtrar
información por tiempos de ejecución.
