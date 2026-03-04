
import random



def registrar_empleado(id,nombre,documento,contraseña):
    empleado={}
    empleado={"id"}=id
    nombre={"nombre"}=nombre
    documento={"documento"}=documento
    contraseña={"contraseña"}=contraseña 
    return empleado


def acceder_plataforma(documento,documento_bd,contraseña,contraseña_bd):
    for intento in range(1,4):
        if documento == documento_bd and contraseña == contraseña_bd:
            print("😍 bienvenido")
        else:
            print("😡 fallaste, intento {intento}")
    return False


def simular_medicion(numero_medidas, rango_inicial, rango_final):
    mediciones=[]
    for _ in range(numero_medidas):
        medida=(random.randint(rango_inicial, rango_final)):
        mediciones.append(medida)
    return mediciones


def calcular_promedio (mediciones):
    return sum(mediciones)/len(mediciones)


def clasifiar_medida(promedio):
    if promedio >0 and promedio <=250:
      print("apagar sistemas")
    elif promedio >250 and promedio <=400:
      print("todo ok")
    elif promedio >400:
      print("Alarma")
    else:
      print ("revisa tus medidas")