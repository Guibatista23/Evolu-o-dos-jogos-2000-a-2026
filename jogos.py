import pandas as pd
import matplotlib.pyplot as plt


data = {
    'Jogo': [
        'Counter-Strike 2', 'Dota 2', 'ARC Raiders', 'FiveM', 
        'PUBG', 'Rust', 'Bongo Cat', 'Overwatch 2', 
        'Marvel Rivals', 'Rainbow Six Siege'
    ],
    'Jogadores_Atuais': [2833314, 421664, 164329, 153338, 103092, 101469, 94719, 88303, 78200, 72699],
    'Pico_24h': [1627561, 869734, 372367, 190134, 652433, 228230, 171695, 164636, 155189, 110858]
}


df = pd.DataFrame(data)


pd.options.display.float_format = '{:,.0f}'.format


plt.figure(figsize=(12, 6))
plt.barh(df['Jogo'], df['Jogadores_Atuais'], color='skyblue', label='Jogadores Atuais')
plt.xlabel('Quantidade de Jogadores')
plt.title('Top 10 Jogos Mais Jogados (Baseado nos seus dados)')
plt.gca().invert_yaxis() 
style='--', alpha=0.7
plt.tight_layout()

print(df)
plt.show()