# -*- coding: utf-8 -*-
"""
Created on Tue Dec 15 16:48:07 2026

@author: derkf
"""


#Pseudo code 1e idee#
'''
# Gegevens klaarzetten #

-bepaal de locatie van de uitgang (exit) op de rand van het doolhof 
-zet huidige locatie (loc) op start 
-maak een lijst 'path' met daarin start (bewaart de huidige route)
-maak een lijst 'visited' met daarin start (onthoudt bezochte vakjes) 



# Zoeken tot de uitgang is bereikt

while loc is niet gelijk aan exit: 
    zoek alle buurvakjes van loc (up, down, right, left) 
    filter de geldige opties: 
        - binnen het doolhof en geen muur 
        - nog niet aanwezig in visited 
        
    if er minstens één geldige optie is: 
        kies de geldige optie die het dichtst bij exit ligt 
        zet loc op dit gekozen vakje 
        voeg loc toe aan path voeg loc toe aan visited 
        
    else: 
        Doodlopend pad --> stap terug verwijder het laatste vakje uit path 
        zet loc op het nieuwe laatste vakje van path 
        
geef path terug als eindresultaat
'''
