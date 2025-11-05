# Leia uma frase e mostre:
# A palavra mais longa e a mais curta.
# A quantidade total de palavras digitadas.
# Dica: use split().
# Solicita ao usuário digitar uma frase
frase = input("Digite uma frase: ")
palavras = frase.split()
if palavras:
    palavra_mais_longa = max(palavras, key=len)
    palavra_mais_curta = min(palavras, key=len)
    total_palavras = len(palavras)
    print("Palavra mais longa:", palavra_mais_longa)
    print("Palavra mais curta:", palavra_mais_curta)
    print("Total de palavras:", total_palavras)
else:
    print("Você não digitou nenhuma palavra.")
