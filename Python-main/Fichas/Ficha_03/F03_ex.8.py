frutas = ["maca", "pera", "melancia", "abacaxi"]
comprimentofruta = [len(fruta) if len(fruta) > 5 else 0 for fruta in frutas]

# for fruta in frutas:
#     if len(fruta) > 5:
#         comprimentofruta.append(len(fruta))
#     else:
#         comprimentofruta.append(0)

print(comprimentofruta)
