from clases.herencia1.taxi import Taxi

def main():
# def __init__(self,matricula,modelo,potenciaCV,numeroLicencia):
    coche = Taxi("123-GTO","Versa",1000,"123-a")
    print("*********")
    print(coche)
    coche.encender()
    coche.subirPasajeros()
    coche.acelerar()
    coche.frenar()
    coche.cobrarCuota()
    0
if __name__ == "__main__":
    main()