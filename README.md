* Suivi de devises (DS2) :

Application console en Python permettant de convertir des devises via l'API "Frankfurter", d'enregistrer l'historique dans un fichier JSON et d'afficher des statistiques simple.

* Équipe et répartition des rôles :
- Yassin Khalfallah : "api.py" et gestion du dépôt GitHub ( Yassinn777/p2 )
- Hamza Zguir : "donnees.py" 
- Eya Seyhi : "produit.py" 

* Structure du projet :
- "api.py" : fonction 'convertir(montant, source="EUR", cible="USD")' .
- "donnees.py" : fonctions 'charger()' et 'sauvegarder(elements)' .
- "produit.py" : menu principal et logique d'interaction .
- "data.json" : historique des conversions enregistrées .

* Voici Installation et lancement
  bash
pip install requests
python produit.py

* Pour millieu compredre le fonctionnement :

1/Afficher l'historique des conversions.

2/Ajouter une conversion( (Et à titre exceptionnel, lors de l'envoi d'un message TND)

3/Rechercher dans l'historique

4/Afficher les statistiques

*Dépôt GitHub
https://github.com/Yassinn777/p2   

 
