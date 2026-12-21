INCLUDE Irvine32.inc                         ; Llama a la librería de cursores, IO y conversiones.

.data                                        ; Inicia el segmento de memoria para variables

;Mensajes:
txt0 BYTE "--------------------------------------------------------------------------",0 ; Decora bienvenida
txt1 BYTE "Programa realizado por el equipo Penguin",0                               ; Mensaje equipo
txt2 BYTE "Cálculo de suma, promedio, mayor y menor de 4 números (ingrese enteros)",0  ; Objetivo de programa
txt3 BYTE "--------------------------------------------------------------------------",0 ; Decora bienvenida

txt4 BYTE "Ingrese el primer numero: ",0     ; Etiqueta num 1
txt5 BYTE "Ingrese el segundo numero: ",0    ; Etiqueta num 2
txt6 BYTE "Ingrese el tercer numero: ",0     ; Etiqueta num 3
txt7 BYTE "Ingrese el cuarto numero: ",0     ; Etiqueta num 4
txt8 BYTE "La suma de los numeros es: ",0    ; Etiqueta salida suma
txt9 BYTE "El promedio de los numeros es: ",0; Etiqueta salida prom
txt10 BYTE "El mayor de los numeros es: ",0  ; Etiqueta salida max
txt11 BYTE "El menor de los numeros es: ",0  ; Etiqueta salida min

msgError BYTE "Error: Entrada invalida. Por favor, reescriba un numero entero puro.",0 ; Mensaje de error
dec_00 BYTE "00",0                           ; Texto a forzar si no hay residuo

;Variables:
n1 DWORD ?                                   ; Reserva de memoria para num 1
n2 DWORD ?                                   ; Reserva de memoria para num 2
n3 DWORD ?                                   ; Reserva de memoria para num 3
n4 DWORD ?                                   ; Reserva de memoria para num 4

buffer BYTE 50 DUP(0)                        ; Arreglo de 50 bytes temporal para validación

;Variables para resultados:
suma DWORD ?                                 ; Reserva memoria para suma
promedio DWORD ?                             ; Reserva memoria para prom
residuo DWORD ?                              ; Reserva memoria para el sobrante (decimales)
mayor DWORD ?                                ; Reserva memoria para max
menor DWORD ?                                ; Reserva memoria para min

.code                                        ; Inicia segmento de código ejecutable
main PROC                                    ; Define la rutina o bloque principal

; Bienvenida del programa:
mov edx, OFFSET txt0                         ; Carga cadena 0 para impresión
call WriteString                             ; Manda directiva de imprimir texto
call Crlf                                    ; Manda imprimir salto de línea
mov edx, OFFSET txt1                         ; Carga cadena 1 para impresión
call WriteString                             ; Imprime txt1
call Crlf                                    ; Salto de línea
mov edx, OFFSET txt2                         ; Carga cadena 2
call WriteString                             ; Imprime txt2
call Crlf                                    ; Salto de línea
mov edx, OFFSET txt3                         ; Carga cadena 3 (Separador final)
call WriteString                             ; Imprime txt3
call Crlf                                    ; Salto de línea
call Crlf                                    ; Salto de línea (doble espacio de estética)

;Ingreso de numeros:

; Número 1
mov edx, OFFSET txt4                         ; Cargar etiqueta "Ingrese el primer numero..."
call WriteString                             ; Imprimir en consola
call ValidarEntrada                          ; Validar que la entrada sea entero puro
mov n1, eax                                  ; Guardar valor validado a memoria (n1)

; Número 2
mov edx, OFFSET txt5                         ; Cargar etiqueta "Ingrese el segundo numero..."
call WriteString                             ; Imprimir en consola
call ValidarEntrada                          ; Validar entrada
mov n2, eax                                  ; Guardar valor validado a memoria (n2)

; Número 3
mov edx, OFFSET txt6                         ; Cargar etiqueta "Ingrese el tercer numero..."
call WriteString                             ; Imprimir en consola
call ValidarEntrada                          ; Validar entrada
mov n3, eax                                  ; Guardar valor validado a memoria (n3)

; Número 4
mov edx, OFFSET txt7                         ; Cargar etiqueta "Ingrese el cuarto numero..."
call WriteString                             ; Mostrar interrogación
call ValidarEntrada                          ; Validar entrada
mov n4, eax                                  ; Guardar valor validado a memoria (n4)

;Operaciones:

;Suma:
mov eax, n1                                  ; Traer n1 al acumulador principal
add eax, n2                                  ; Sumar n2 y guardarlo en EAX
add eax, n3                                  ; Sumar n3 a EAX
add eax, n4                                  ; Sumar n4 a EAX
mov suma, eax                                ; Guardar la suma total de vuelta a RAM

;Promedio:
mov eax, suma                                ; Colocar el Total dentro de EAX
cdq                                          ; Extender el signo de EAX hacia EDX (pre-división)
mov ebx, 4                                   ; Usar EBX de divisor con el valor constante '4'
idiv ebx                                     ; Dividir con signo EAX entre EBX
mov promedio, eax                            ; Guardar el cociente exacto final en memoria
mov residuo, edx                             ; Guardar el residuo matemático devuelto por EDX

; Mayor y menor:

; Asumimos que el primer numero es el mayor y el menor:
mov eax, n1                                  ; Cargamos n1 como sujeto temporal de evaluación
mov ebx, n1                                  ; Asumir n1 como el Mayor actual
mov ecx, n1                                  ; Asumir n1 como el Menor actual

; Revisamos el segundo numero:
mov eax, n2                                  ; Ahora cargamos a n2 como sujeto temporal

cmp eax, ebx                                 ; ¿n2 es más grande que nuestro Mayor actual (EBX)?
jle revisarMenor2                            ; Si no lo es (es <=), saltar al bloque de revisión menor
mov ebx, eax                                 ; Si fue mayor, nuestro Mayor actual EBX ahora será n2

revisarMenor2:
cmp eax, ecx                                 ; ¿n2 es más pequeño que Menor actual (ECX)?
jge siguienteNumero3                         ; Si no lo es (es >=), pasa al siguiente digito
mov ecx, eax                                 ; Si es menor, ECX ahora actualiza a n2

; Revisamos el tercer numero:
siguienteNumero3:
mov eax, n3                                  ; Cargamos a n3 como sujeto 

cmp eax, ebx                                 ; ¿n3 > Mayor actual?
jle revisarMenor3                            ; Salta si <=
mov ebx, eax                                 ; Si sí, sobreescribe Mayor actual

revisarMenor3:
cmp eax, ecx                                 ; ¿n3 < Menor actual?
jge siguienteNumero4                         ; Salta al próximo si n3 fue >=
mov ecx, eax                                 ; Si fue <, sobreescribe Menor actual

; Revisamos el cuarto numero:
siguienteNumero4:
mov eax, n4                                  ; Cargamos el último sujeto n4

cmp eax, ebx                                 ; ¿n4 > Mayor actual?
jle revisarMenor4                            ; Si no saltar a evaluar menor
mov ebx, eax                                 ; Reemplazar campeón mayor

revisarMenor4:
cmp eax, ecx                                 ; ¿n4 < Menor actual?
jge siguientefinal                           ; Brinca si falló la sentencia de menor
mov ecx, eax                                 ; Nuevo menor absoluto es n4

; Guardamos el mayor y el menor:
siguientefinal:
mov mayor, ebx                               ; Liberar caché enviando EBX final a RAM
mov menor, ecx                               ; Liberar ECX a la RAM

; Mostrar resultados:

; Mostrar suma:
mov edx, OFFSET txt8                         ; Carga etiqueta "Suma es..."
call WriteString                             ; Manda a imprimir
mov eax, suma                                ; Mueve valor final a EAX (Exigencia de WriteInt)
call WriteInt                                ; Escribe valor (incluye signo +/-)
call Crlf                                    ; Salta de línea

; Mostrar promedio:
mov edx, OFFSET txt9                         ; Carga etiqueta "Promedio..."
call WriteString                             ; Imprime texto
mov eax, promedio                            ; Sube solo el entero del promedio
call WriteInt                                ; Imprimir parte entera (+X)
mov al, '.'                                  ; Cargar un simple char de punto a la cola
call WriteChar                               ; Imprime literal "."

mov eax, residuo                             ; Rescatamos residuo bruto 0..3 
cmp eax, 0                                   ; ¿El residuo es positivo neutral?
jge calcular_decimal                         ; Avanza si es positivo
neg eax                                      ; Si era negativo convertirlo usando NOT + 1

calcular_decimal:
imul eax, 25                                 ; Multiplica para obtener el valor numérico decimal (/100)
cmp eax, 0                                   ; Evalúa si el residuo exacto multiplicó 0
jne imprimir_dec                             ; Si no fue 0 (o sea, 25, 50, 75) omítete la excepción
mov edx, OFFSET dec_00                       ; Si sí fue 0, carga texto "00" artificialmente
call WriteString                             ; Lo escribe para formar ".00"
jmp fin_decimal                              ; Concluye y salta todo abajo de esto

imprimir_dec:
call WriteDec                                ; Imprime el (25, 50, 75) puro y sin signo

fin_decimal:
call Crlf                                    ; Remata la estética bajando una fila

; Mostrar mayor:
mov edx, OFFSET txt10                        ; Carga etiqueta "Mayor es "
call WriteString                             ; Muestra en consola
mov eax, mayor                               ; Baja a registro lo que resguardamos
call WriteInt                                ; Imprime
call Crlf                                    ; Brinca línea

; Mostrar menor:
mov edx, OFFSET txt11                        ; Cargar "Menor es "
call WriteString                             ; Imprimir texto
mov eax, menor                               ; Cargar el valor del menor
call WriteInt                                ; Imprimir numérico
call Crlf                                    ; Salto de línea

    exit                                     ; Finalizar la rutina OS controlada
main ENDP                                    ; Demarcar el final del main de procedure

; =========================================================================
; Procedimiento ValidarEntrada
; Verifica caracter por caracter que la respuesta tecleada no tenga letras
; Evita que ReadInt crashee la PC cuando ingresas variables inválidas
; =========================================================================
ValidarEntrada PROC
leer_teclado:
    mov edx, OFFSET buffer                   ; Proveer origen del buffer a la memoria
    mov ecx, LENGTHOF buffer                 ; Asigna un límite explícito de tamaño (50)
    call ReadString                          ; Captura caracteres ingresados
    
    cmp eax, 0                               ; ¿Enter vacío sin letras?
    je input_invalido                        ; Excepción forzada por vacío
    
    mov ecx, eax                             ; Respaldar longitud a ECX para el loop
    mov esi, OFFSET buffer                   ; Instala apuntador sobre el primer caracter
    mov al, [esi]                            ; Carga en AL primer caracter
    cmp al, '-'                              ; ¿Es símbolo negativo (-)?
    jne bucle_revision                       ; De no ser un guion, saltar y proceder
    inc esi                                  ; Avanzar pointer un byte extra
    dec ecx                                  ; Descuenta repetición del loop
    jz input_invalido                        ; ¿Frase era un solo guion (-)? Falla

bucle_revision:
    mov al, [esi]                            ; Extrae caracter segun puntero (ESI) 
    cmp al, '0'                              ; ¿Es un símbolo?
    jb input_invalido                        ; Falla si se detectan comas, espacios, etc.
    cmp al, '9'                              ; ¿Es una letra?
    ja input_invalido                        ; Falla si se detectan letras del alfabeto
    inc esi                                  ; Recorre a puntero de lectura (+1)
    loop bucle_revision                      ; Continúa revisión descontando Loop
    
    ; Conversion Manual de String a Integer
    mov esi, OFFSET buffer                   ; Apuntar de nuevo ESI al inicio del texto
    xor eax, eax                             ; Limpiar acumulador final EAX a 0
    xor ebx, ebx                             ; Limpiar EBX para almacenar dígitos
    xor edi, edi                             ; EDI funcionará como bandera negativo
    
    mov bl, [esi]                            ; Leer primer caracter
    cmp bl, '-'                              ; ¿Es un signo menos?
    jne bucle_conversion                     ; Si no es, iniciar conversión directa
    inc edi                                  ; Encender bandera de negativo (EDI=1)
    inc esi                                  ; Avanzar al caracter numérico
    
bucle_conversion:
    mov bl, [esi]                            ; Cargar digito actual en BL
    cmp bl, 0                                ; ¿Es el terminador nulo?
    je aplicar_signo                         ; Saltar a final si llegó al nulo
    sub bl, '0'                              ; Pasar ASCII a valor numérico real
    imul eax, 10                             ; Recorrer posición decimal (x10)
    jo input_invalido                        ; Rechazar si supera límite 32 bits
    add eax, ebx                             ; Sumarle la unidad actual
    jo input_invalido                        ; Rechazar si ocurre overflow
    inc esi                                  ; Siguiente letra
    jmp bucle_conversion                     ; Repetir ciclo

aplicar_signo:
    cmp edi, 1                               ; Consultar si bandera negativa es 1
    jne final_valido                         ; Si es positivo, EAX ya está listo
    neg eax                                  ; Ejecutar cambio de signo a negativo
    jmp final_valido                         ; Terminar

input_invalido:
    mov edx, OFFSET msgError                 ; Carga error string
    call WriteString                         ; Proyectalo en consola
    call Crlf                                ; Genera espacio nuevo
    jmp leer_teclado                         ; Relanza incondicionalmente al usuario

final_valido:
    ret                                      ; Regresa a bloque main con EAX listo
ValidarEntrada ENDP                          ; Fin del procedimiento

END main                                     ; Terminar archivo fuente total