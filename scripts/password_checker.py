correct_password = "admin123"

attempt = input("Mot de passe: ")

if attempt == correct_password:
    print("✅ Accès autorisé")
else:
    print("❌ Accès refusé")
