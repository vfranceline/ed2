import pandas as pd

import matplotlib.pyplot as plt

dados = pd.read_csv('ai_assistant_usage_student_life.csv')

print(dados)

dados.shape

print(dados.describe())

print(dados['TotalPrompts'])

sortTemposCrescente = dados.sort_values('SessionLengthMin', ascending=True)
print(sortTemposCrescente)

sortTemposDecrescente = dados.sort_values('SessionLengthMin', ascending=False)
print(sortTemposDecrescente)

sortAssistanceLevel = dados.sort_values('AI_AssistanceLevel')
print(sortAssistanceLevel)

sortTotalPrompts = dados.sort_values('TotalPrompts')
print(sortTotalPrompts)

semDuplicatas = dados.drop_duplicates('TotalPrompts')
print(semDuplicatas.sort_values('TotalPrompts'))

onlyCS = dados[dados['Discipline'] == 'Computer Science']
print(onlyCS)

codingTask = dados[dados['TaskType'] == 'Coding']
print(codingTask)

codingTaskNotCS = codingTask[codingTask['Discipline'] != 'Computer Science']
print(codingTaskNotCS)

agrupadoUsedAgain = dados.groupby(by="UsedAgain")
print(agrupadoUsedAgain.size())

contagem = dados.groupby("UsedAgain").size()
contagem.plot.pie(
    autopct='%1.1f%%',
    ylabel='',
    title='Distribuição de UsedAgain'
)
plt.show()