* Journal de bord, Suivi de devises (DS2)

1/ Répartition du travail :  
- Yassin Khalfallah : développement de "api.py" (appel API Frankfurter, gestion des erreurs, correction `timeout`) et gestion du dépôt GitHub (Yassinn777/p2).  
- Hamza Zguir : développement de "donnees.py" (chargement et sauvegarde de l'historique dans "data.json").  
- Eya Seyhi : développement de "produit.py" (menu interactif, horodatage, gestion du cas `TND`, statistiques).  

2/ Difficultés rencontrées et solutions :  
- Accès GitHub : blocage initial au 'push' résolu en ajoutant les collaborateurs sur 'Yassinn777/p2'.  

- Nommage des fichiers : harmonisation de 'produits.py' vers 'produit.py' pour garder la cohérence avec 'README.md'.  

- Cas exceptionnel 'TND' : devise non supportée par Frankfurter, gérée par un message clair sans faire planter l'application.  

- Corrections rapides : 'timeout=08' changé en 'timeout=8' dans 'api.py' et 'if __name__ == "__main__":' corrigé dans 'produit.py'.  

Équipe
Yassin Khalfallah 
Hamza Zguir
Eya Seyhi
