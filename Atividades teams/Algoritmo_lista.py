Lista = ["TheNeedforSpeed","NeedForSpeedUnderground","NeedForSpeedUnderground2","NeedForSpeedMostWanted","NeedForSpeedCarbon","NeedForSpeedProStreet","NeedForSpeedUndercover","NeedForSpeedRivals","NeedForSpeedHotPursuit","NeedForSpeedTheRun","NeedForSpeedWorld","NeedForSpeed2015","NeedForSpeedPayback","NeedForSpeedHeat","NeedforSpeedUnbound"]

#ordenação
Lista.sort()
#inversão
Lista.reverse()
#adicionar
Lista.append("NFS")
#inserir
Lista.insert(9,"NeedForSpeedNitro")
#index mostra a posição(índice) do elemento
Lista.index("NeedForSpeedPayback")
#remover
Lista.remove("NeedForSpeedWorld")
#remover o último elemento
Lista.pop()
#tamanho da lista
print(len(Lista))
for listas in Lista:
    print(listas)
