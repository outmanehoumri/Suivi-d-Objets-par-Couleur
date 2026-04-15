# Suivi d’Objets par Couleur avec OpenCV
**Projet de fin de module** – Master Spécialisé *Systèmes intelligents pour l’éducation*

## 🎯 Présentation
Système de **détection et suivi d’objets en temps réel** basé uniquement sur la **couleur** (espace HSV).  
Interface de calibration interactive (trackbars) + affichage du centre et du cercle englobant.

**Fonctionnalités :**
- Calibration HSV en direct
- Filtrage morphologique (érosion + dilatation)
- Détection de multiples objets
- Calcul du centroïde via moments d’image
- 30 FPS sur machine standard

## 🛠 Technologies
- **Python 3**
- **OpenCV** (capture, traitement, contours)
- **NumPy**

## 📥 Installation
```bash
pip install opencv-python numpy

Voir le rapport complet dans mon linkedin pour tous les détails
