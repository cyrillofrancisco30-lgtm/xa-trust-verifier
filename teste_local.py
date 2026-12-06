import os
print("--- TESTE LOCAL XT9 ---")
for f in ["index.html", "login.html", "upload.html", "assinatura.html", "verificar.html", "app.py", "main.py", "verifier.py", "requirements.txt"]:
    print(f"{f} -> {'EXISTE ✅' if os.path.exists(f) else 'FALTA ❌'}")
print("\nArquivos na pasta:")
for f in sorted(os.listdir(".")):
    print(f" - {f}")
