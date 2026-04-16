import cv2
import numpy as np
import sys

def nothing(x):
    pass

def main():
    print("Initialisation de la webcam...")
    # 0 est l'index par défaut de la webcam intégrée.
    # cv2.CAP_DSHOW est ajouté pour améliorer la compatibilité sur Windows.
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Erreur : Impossible d'ouvrir la webcam.")
        sys.exit()

    # --- CONFIGURATION GUI (Trackbars) ---
    cv2.namedWindow("Réglages")

    # Couleur pour le dessin (BGR) : Ici un Cercle Jeune (0, 255, 255)
    drawing_color = (0, 255, 255)
    
    # Création des Trackbars pour modifier les valeurs HSV en temps réel
    cv2.createTrackbar("H Min", "Réglages", 100, 179, nothing)
    cv2.createTrackbar("H Max", "Réglages", 140, 179, nothing)
    cv2.createTrackbar("S Min", "Réglages", 150, 255, nothing)
    cv2.createTrackbar("S Max", "Réglages", 255, 255, nothing)
    cv2.createTrackbar("V Min", "Réglages", 0, 255, nothing)
    cv2.createTrackbar("V Max", "Réglages", 255, 255, nothing)

    print("Interface de réglages activée.")
    print("Ajustez les curseurs pour calibrer la couleur.")
    print("Appuyez sur 'q' pour quitter.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # 1. Floutage (Pré-traitement)
        blurred = cv2.GaussianBlur(frame, (11, 11), 0)

        # 2. Conversion HSV
        hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)

        # 3. Lecture des valeurs des Trackbars
        h_min = cv2.getTrackbarPos("H Min", "Réglages")
        h_max = cv2.getTrackbarPos("H Max", "Réglages")
        s_min = cv2.getTrackbarPos("S Min", "Réglages")
        s_max = cv2.getTrackbarPos("S Max", "Réglages")
        v_min = cv2.getTrackbarPos("V Min", "Réglages")
        v_max = cv2.getTrackbarPos("V Max", "Réglages")

        # 4. Création du Masque
        lower_color = np.array([h_min, s_min, v_min])
        upper_color = np.array([h_max, s_max, v_max])
        mask = cv2.inRange(hsv, lower_color, upper_color)

        # 5. Nettoyage (Morphologie)
        # Érosion : Grignote les bords blancs pour supprimer les petits points isolés (bruit)
        mask = cv2.erode(mask, None, iterations=2)
        # Dilatation : Regonfle les zones blanches restantes pour bien remplir l'objet
        mask = cv2.dilate(mask, None, iterations=2)

        # 5. Détection de Contours
        # cv2.findContours renvoie une liste de contours (liste de points)
        contours, _ = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        center = None

        # Si on a trouvé au moins un contour
        if len(contours) > 0:
            # Parcourir tous les contours (au lieu de juste le plus gros)
            for c in contours:
                # On trouve le cercle minimum qui englobe ce contour
                ((x, y), radius) = cv2.minEnclosingCircle(c)
                
                # On ne traite que les objets assez grands (rayon > 10)
                if radius > 10:
                    # On calcule le "moment" pour trouver le centre exact (barycentre)
                    M = cv2.moments(c)
                    # Eviter la division par zéro
                    if M["m00"] > 0:
                        center = (int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"]))

                        # 6. Affichage (Dessin)
                        # Dessiner le cercle autour de l'objet
                        cv2.circle(frame, (int(x), int(y)), int(radius), drawing_color, 2)
                        # Dessiner un point au centre
                        cv2.circle(frame, center, 5, (0, 0, 255), -1)

        # Affichage des fenêtres
        cv2.imshow('Suivi d\'objet (Resultat)', frame)
        cv2.imshow('Masque (Vue binaire)', mask)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
