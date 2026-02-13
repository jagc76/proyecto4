import cv2
from cvzone.HandTrackingModule import HandDetector # nos dectecta las manos


webcam = cv2.VideoCapture(0) # si se tiene dos camaras se coloca 1 o 2 pero si se tiene una se coloca 0
rastreador = HandDetector(detectionCon=0.8, maxHands=2) # se coloca que detecte un 80% y maximo 2 manos

while True:

    # en python se puede guardar 2 variables nos guarda la variable que nos indica si el proceso es exitoso y la img
    exito, imagen = webcam.read()  
    imagen = cv2.resize(imagen, (1280, 720))
    coordenadas_manos, imagen_manos = rastreador.findHands(imagen)

    # print(coordenadas_manos)

    cv2.imshow("Proyecto 4 -IA", imagen)

    if cv2.waitKey(1) != -1:
        break

webcam.release()
cv2.destroyAllWindows()

