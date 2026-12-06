# -*- coding: utf-8 -*-
"""
Proyecto: El Cazador de Contraseñas
Curso: Programación (213023) — Fase 5
Estudiante: Adrian Arturo Granados Granados 
Universidad Nacional Abierta y a Distancia — UNAD
Fecha: Diciembre 2026
"""

import random
import string

# ------------------- EXCEPCIONES PERSONALIZADAS -------------------
class ErrorLongitudInvalida(Exception):
    """Se lanza cuando el usuario ingresa una longitud menor a 8"""
    pass

class ErrorDatoNoNumerico(Exception):
    """Se lanza cuando el usuario ingresa algo que no es un número"""
    pass

class ErrorContrasenaInvalida(Exception):
    """Se lanza cuando la contraseña no cumple los requisitos"""
    pass


# ------------------- CLASE CONTRASEÑA -------------------
class Contrasena:
    """Clase encargada de generar y validar contraseñas aleatorias"""
    
    # Conjunto de caracteres especiales permitidos
    CARACTERES_ESPECIALES = "¿¡?=)(/¨*+-%&$#!."
    
    def __init__(self, longitud):
        self.longitud = longitud
        self.valor = ""
        self.es_valida = False
    
    def generar(self):
        """
        Genera una contraseña aleatoria con la longitud indicada.
        Asegura que contenga: mayúscula, minúscula, número y carácter especial.
        """
        # Definir grupos de caracteres
        mayusculas = string.ascii_uppercase    # A-Z
        minusculas = string.ascii_lowercase    # a-z
        numeros = string.digits                 # 0-9
        especiales = self.CARACTERES_ESPECIALES
        
        # Asegurar al menos un carácter de cada tipo obligatorio
        caracteres = [
            random.choice(mayusculas),
            random.choice(minusculas),
            random.choice(numeros),
            random.choice(especiales)
        ]
        
        # Combinar todos los tipos para rellenar el resto
        todos = mayusculas + minusculas + numeros + especiales
        
        # Completar hasta alcanzar la longitud deseada
        while len(caracteres) < self.longitud:
            c = random.choice(todos)
            if c not in caracteres:  # Sin caracteres repetidos
                caracteres.append(c)
        
        # Mezclar aleatoriamente el orden
        random.shuffle(caracteres)
        
        # Convertir lista a texto
        self.valor = "".join(caracteres)
        return self.valor
    
    def validar(self):
        """
        Verifica si la contraseña cumple todas las reglas:
        - Longitud mínima 8
        - Al menos 1 mayúscula, 1 minúscula, 1 número, 1 especial
        - Sin caracteres repetidos
        """
        # 1. Verificar longitud
        if len(self.valor) < 8:
            return False
        
        # 2. Verificar que no haya caracteres repetidos
        if len(set(self.valor)) != len(self.valor):
            return False
        
        # 3. Verificar cada tipo requerido
        tiene_mayus = any(c.isupper() for c in self.valor)
        tiene_minus = any(c.islower() for c in self.valor)
        tiene_numero = any(c.isdigit() for c in self.valor)
        tiene_especial = any(c in self.CARACTERES_ESPECIALES for c in self.valor)
        
        self.es_valida = tiene_mayus and tiene_minus and tiene_numero and tiene_especial
        return self.es_valida


# ------------------- CLASE COFRE -------------------
class Cofre:
    """Clase que representa los cofres con diferentes valores de puntos"""
    
    # Tipos de cofres disponibles con sus puntos
    TIPOS = {
        "Común": 10,
        "Raro": 25,
        "Legendario": 50,
        "Maldito": -20
    }
    
    def __init__(self, tipo=None):
        # Si no se especifica tipo, elegir uno aleatorio positivo
        if tipo is None:
            self.tipo = random.choice(["Común", "Raro", "Legendario"])
        else:
            self.tipo = tipo
        self.puntos = self.TIPOS[self.tipo]
    
    def __str__(self):
        """Representación en texto del cofre"""
        return f" Cofre {self.tipo} → {'+' if self.puntos >= 0 else ''}{self.puntos} puntos"


# ------------------- CLASE JUEGO -------------------
class JuegoCazador:
    """Clase principal que administra el flujo completo del juego"""
    
    def __init__(self):
        self.puntaje_total = 0
        self.ronda = 0
    
    def validar_longitud(self, entrada_usuario):
        """
        Valida que la longitud ingresada sea un número entero >= 8
        Lanza excepciones personalizadas si hay errores
        """
        try:
            longitud = int(entrada_usuario)
        except ValueError:
            raise ErrorDatoNoNumerico(" Error: Debes ingresar un número entero.")
        
        if longitud < 8:
            raise ErrorLongitudInvalida(" Error: La longitud debe ser mínimo 8 caracteres.")
        
        return longitud
    
    def jugar_ronda(self):
        """Ejecuta una ronda completa del juego"""
        self.ronda += 1
        print(f"\n{'='*50}")
        print(f" RONDA {self.ronda}")
        print(f"{'='*50}")
        
        # Paso 1: Pedir y validar longitud
        while True:
            try:
                entrada = input(" Ingresa la longitud de la contraseña (mínimo 8): ")
                longitud = self.validar_longitud(entrada)
                break
            except (ErrorLongitudInvalida, ErrorDatoNoNumerico) as e:
                print(e)
        
        # Paso 2: Generar contraseña
        contraseña = Contrasena(longitud)
        valor_generado = contraseña.generar()
        print(f"\n Contraseña generada: {valor_generado}")
        
        # Paso 3: Validar contraseña
        if contraseña.validar():
            print(" ¡Contraseña VÁLIDA! Se abre un cofre...")
            cofre = Cofre()
        else:
            print(" ¡Contraseña INVÁLIDA! Se abre un cofre MALDITO...")
            cofre = Cofre("Maldito")
        
        # Paso 4: Mostrar resultado y actualizar puntaje
        print(cofre)
        self.puntaje_total += cofre.puntos
        print(f" Puntaje acumulado: {self.puntaje_total}")
    
    def iniciar(self):
        """Punto de entrada: inicia el juego completo"""
        print("="*50)
        print("        EL CAZADOR DE CONTRASEÑAS ")
        print("="*50)
        print("¡Genera contraseñas válidas para abrir cofres y ganar puntos!")
        print("Reglas: mínimo 8 caracteres, 1 mayúscula, 1 minúscula,")
        print("1 número, 1 carácter especial y sin repetidos.\n")
        
        while True:
            try:
                self.jugar_ronda()
                
                # Preguntar si desea continuar
                continuar = input("\n¿Quieres jugar otra ronda? (s/n): ").strip().lower()
                if continuar != 's':
                    print(f"\n{'='*50}")
                    print(f" ¡JUEGO FINALIZADO! Puntaje total: {self.puntaje_total}")
                    print(f"¡Gracias por jugar! ")
                    print(f"{'='*50}")
                    break
            except KeyboardInterrupt:
                print("\n\n Juego interrumpido por el usuario.")
                break
            except Exception as e:
                print(f" Error inesperado: {e}")


# ------------------- EJECUCIÓN DEL PROGRAMA -------------------
if __name__ == "__main__":
    juego = JuegoCazador()
    juego.iniciar()
