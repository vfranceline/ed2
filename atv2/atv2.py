import pandas as pd
import time

dados = pd.read_csv("ai_assistant_usage_student_life.csv")

coluna = dados["SatisfactionRating"].tolist()


#### Implemente o Quicksort usando o primeiro elemento como pivô;

def quicksort(lista): #não funciona para arquivos com mais de 1000 elementos
    if len(lista) <= 1:
        return lista
    else:
        pivo = lista[0]
        menores = [x for x in lista[1:] if x <= pivo]
        maiores = [x for x in lista[1:] if x > pivo]
        return quicksort(menores) + [pivo] + quicksort(maiores)
    
def quicksort_iterativo(lista):
    pilha = [(0, len(lista)-1)]

    while pilha:
        inicio, fim = pilha.pop()
        if inicio >= fim:
            continue
        
        pivo = lista[inicio]
        i, j = inicio, fim

        while i <= j:
            while lista[i] < pivo:
                i += 1
            while lista[j] > pivo:
                j -= 1
            if i <= j:
                lista[i], lista[j] = lista[j], lista[i]
                i += 1
                j -= 1

        pilha.append((inicio, j))
        pilha.append((i, fim))

    return lista
    
# coluna_ordenada = quicksort_iterativo(coluna)

# dados_qs_first = dados.set_index("SatisfactionRating").loc[coluna_ordenada].reset_index()
# print(dados_qs_first)


#### Reimplemente o Quicksort usando o elemento do meio como pivô; 

def quicksort_pivo_half(lista):
    pilha = [(0, len(lista)-1)]

    while pilha:
        inicio, fim = pilha.pop()

        if inicio >= fim:
            continue
        

        pivo = lista[(inicio + fim) // 2]

        i, j = inicio, fim

        while i <= j:
            while lista[i] < pivo:
                i += 1
            while lista[j] > pivo:
                j -= 1
            if i <=j:
                lista[i], lista[j] = lista[j], lista[i]
                i += 1
                j -= 1
        pilha.append((inicio, j))
        pilha.append((i, fim))
    
    return lista

# coluna_ordenada_pivo_half = quicksort_pivo_half(coluna)

# dados_qs_half = dados.set_index("SatisfactionRating").loc[coluna_ordenada_pivo_half].reset_index()
# print(dados_qs_half)


#### Implemente o Shellsort ou Heapsort; 

def heapfy(lista, n , i):
    maior = i
    esq = 2 * i + 1
    direita = 2 * i + 2

    if esq < n and lista[i] < lista[1]:
        maior = esq

    if direita < n and lista[maior] < lista[direita]:
        maior = direita

    if maior != i:
        lista[i], lista[maior] =  lista[maior], lista[i]
        heapfy(lista, n, maior)

def heapsort(lista):
    n = len(lista)

    for i in range(n//2, -1, -1):
        heapfy(lista, n, i)

    for i in range(n-1, 0, -1):
        lista[i], lista[0] = lista[0], lista[i]

        heapfy(lista, i, 0)

    return lista

# coluna_ordenada_heapsort = heapsort(coluna)

# dados_heap = dados.set_index("SatisfactionRating").loc[coluna_ordenada_heapsort].reset_index()
# print(dados_heap)

# Compare os desempenhos (tempo de execução) das implementações. 

coluna_original = coluna[:]

# quickSort pivô início
inicio = time.time()
qs_first = quicksort_iterativo(coluna_original)
tempo_qs_first = time.time() - inicio
dados_qs_first = dados.set_index("SatisfactionRating").loc[qs_first].reset_index()
print(dados_qs_first)
print(f"Tempo QuickSort (pivô primeiro): {tempo_qs_first:.6f} s \n")


# quickSort pivô meio
inicio = time.time()
qs_half = quicksort_pivo_half(coluna_original)
tempo_qs_half = time.time() - inicio
dados_qs_half = dados.set_index("SatisfactionRating").loc[qs_half].reset_index()
print(dados_qs_half)
print(f"Tempo QuickSort (pivô meio): {tempo_qs_half:.6f} s \n")


# heapSort
inicio = time.time()
heap = heapsort(coluna_original)
tempo_heap = time.time() - inicio
dados_heap = dados.set_index("SatisfactionRating").loc[heap].reset_index()
print(dados_heap)
print(f"Tempo HeapSort: {tempo_heap:.6f} s")