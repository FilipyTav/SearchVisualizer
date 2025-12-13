# A* Pathfinding Visualizer

Um visualizador baseado em Python para o algoritmo A* de busca de caminhos, utilizando `pygame`. Essa ferramenta permite visualizar em tempo real os passos do algoritmo A*, com a capacidade de interagir colocando paredes, definindo posições de início/fim e vendo o progresso da busca do algoritmo.

## Menor Caminho:
![Encontra o menor caminho](./imgs/a_star_path.png) 

## Animação:
![Mostra quais nodes foram analisados - Animação](./imgs/a_star_anim.png) 

## Funcionalidades

- **Grade Interativa**: Use o mouse para colocar paredes, definir pontos de início e fim.
- **Visualização A\***: Acompanhe o processo de busca do algoritmo passo a passo.
- **Geração de Labirinto**: Gere labirintos aleatórios ou estruturas de labirinto usando o **algoritmo DFS**.
- **Função de Reset**: Redefina a grade e todos os parâmetros para uma nova busca.
- **Controle da Busca**: Inicie e pause a busca A*, coloque paredes e controle a grade por eventos de teclado e mouse.

## Controles

### Controles do Mouse

- **Clique Esquerdo (1)**: Define a posição de início ou coloca paredes(pressione w para alternar).
- **Clique Direito (3)**: Define a posição de fim.
- **Arraste do Mouse**: Ao colocar paredes, segure e arraste para colocar múltiplas paredes.

### Controles de Teclado

- **`W`**: Alterna entre o modo de colocação de paredes. Clique com o botão esquerdo para colocar paredes ou definir a posição de início.
- **`R`**: Limpa a grade
- **`SPACE`**: Gera um labirinto aleatório utilizando DFS
- **`A`**: Inicia a busca A* e visualiza os passos do algoritmo.
- **`E`**: Gera paredes aleatórias na grade.
- **`Q`**: Sai do aplicativo.


## Grupo

- Filipy Tavares dos Santos
- Luiz Otávio Machado Seles
- Naum Calebe Felix Sarti

## Requisitos

- Python 3.x
- Biblioteca `pygame` (pode ser instalada via `pip install pygame`)

## Instalação

1. Clone o repositório ou baixe os arquivos do projeto.

2. Instale as dependências:

    ```bash
    pip install -r requirements.txt
    ```

3. Execute o visualizador:

    ```bash
    python main.py
    ```

## Como Funciona

- O algoritmo A* é acionado ao pressionar a tecla `A`. A busca será animada passo a passo, mostrando as listas de nós abertos e fechados, além do caminho final quando a busca for concluída.
- A grade pode ser redefinida a qualquer momento com a tecla `R`.
