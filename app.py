# ==========================================
# CALCULATEUR DE TEMPS DE VIE
# Auteur : Votre Nom
# ==========================================

print("=" * 60)
print("            CALCULATEUR DE TEMPS DE VIE")
print("=" * 60)

# Saisie de l'âge
age = int(input("Entrez votre âge (en années) : "))

# Conversions du temps
mois = age * 12
semaines = age * 52
jours = age * 365
heures = jours * 24
minutes = heures * 60
secondes = minutes * 60

# Calcul des battements du cœur
battements = minutes * 70

# Calcul des respirations
respirations = minutes * 16

# Affichage
print("\n" + "=" * 60)
print("                RÉSULTATS")
print("=" * 60)

print(f"Âge                     : {age} ans")
print(f"Mois vécus              : {mois:,}")
print(f"Semaines vécues         : {semaines:,}")
print(f"Jours vécus             : {jours:,}")
print(f"Heures vécues           : {heures:,}")
print(f"Minutes vécues          : {minutes:,}")
print(f"Secondes vécues         : {secondes:,}")

print("-" * 60)

print(f"❤️ Battements du cœur   : {battements:,}")
print(f"🌬️ Respirations         : {respirations:,}")

print("=" * 60)
print("Calcul basé sur :")
print("- 70 battements du cœur par minute")
print("- 16 respirations par minute")
print("=" * 60)
print("Merci d'avoir utilisé le Calculateur de Temps de Vie !")
print("=" * 60)